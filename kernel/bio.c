// Buffer cache.
//
// The buffer cache is a hash table of buf structures holding
// cached copies of disk block contents.  Caching disk blocks
// in memory reduces the number of disk reads and also provides
// a synchronization point for disk blocks used by multiple processes.
//
// Interface:
// * To get a buffer for a particular disk block, call bread.
// * After changing buffer data, call bwrite to write it to disk.
// * When done with the buffer, call brelse.
// * Do not use the buffer after calling brelse.
// * Only one process at a time can use a buffer,
//     so do not keep them longer than necessary.


#include "types.h"
#include "param.h"
#include "spinlock.h"
#include "sleeplock.h"
#include "riscv.h"
#include "defs.h"
#include "fs.h"
#include "buf.h"

#define NBUCKET 13

struct bucket {
  struct spinlock lock;
  struct buf *head;
};

struct {
  // Only cache misses take evict. Never acquire it with a bucket locked.
  struct spinlock evict;
  struct bucket bucket[NBUCKET];
  struct buf buf[NBUF];
  struct buf *unused; // not yet assigned to a block; protected by evict
} bcache;

static struct bucket*
bucketfor(uint blockno)
{
  return &bcache.bucket[blockno % NBUCKET];
}

void
binit(void)
{
  struct buf *b;

  initlock(&bcache.evict, "bcache.evict");
  for(int i = 0; i < NBUCKET; i++)
    initlock(&bcache.bucket[i].lock, "bcache.bucket");

  // Keep unassigned buffers out of the hash table.
  for(b = bcache.buf; b < bcache.buf+NBUF; b++){
    initsleeplock(&b->lock, "buffer");
    b->next = bcache.unused;
    bcache.unused = b;
  }
}

// The caller holds the bucket lock. Pin a matching buffer before unlocking.
static struct buf*
blookup(struct bucket *bucket, uint dev, uint blockno)
{
  for(struct buf *b = bucket->head; b; b = b->next){
    if(b->dev == dev && b->blockno == blockno){
      b->refcnt++;
      return b;
    }
  }
  return 0;
}

// The caller holds evict. Return a reserved buffer detached from any bucket.
// Take only one bucket lock at a time, including when old and new buckets match.
static struct buf*
brecycle(void)
{
  struct buf *b;

  if(bcache.unused){
    b = bcache.unused;
    bcache.unused = b->next;
    b->refcnt = 1;
    return b;
  }

  for(;;){
    struct buf *victim = 0;
    struct bucket *oldbucket = 0;
    uint oldest = 0;

    for(int i = 0; i < NBUCKET; i++){
      struct bucket *bucket = &bcache.bucket[i];
      acquire(&bucket->lock);
      for(b = bucket->head; b; b = b->next){
        if(b->refcnt == 0 && (victim == 0 || b->lastuse < oldest)){
          victim = b;
          oldbucket = bucket;
          oldest = b->lastuse;
        }
      }
      release(&bucket->lock);
    }
    if(victim == 0)
      panic("bget: no buffers");

    acquire(&oldbucket->lock);
    // A cache hit may have used this buffer while we scanned other buckets.
    // evict prevents its identity or bucket from changing during the scan.
    if(victim->refcnt != 0 || victim->lastuse != oldest){
      release(&oldbucket->lock);
      continue;
    }
    struct buf **link = &oldbucket->head;
    while(*link != victim)
      link = &(*link)->next;
    *link = victim->next;
    victim->refcnt = 1;
    release(&oldbucket->lock);
    return victim;
  }
}

// Look through buffer cache for block on device dev.
// If not found, allocate a buffer.
// In either case, return locked buffer.
static struct buf*
bget(uint dev, uint blockno)
{
  struct buf *b;
  struct bucket *bucket = bucketfor(blockno);

  acquire(&bucket->lock);
  b = blookup(bucket, dev, blockno);
  release(&bucket->lock);
  if(b){
    acquiresleep(&b->lock);
    return b;
  }

  acquire(&bcache.evict);
  // Another miss may have installed this block before we acquired evict.
  acquire(&bucket->lock);
  b = blookup(bucket, dev, blockno);
  release(&bucket->lock);
  if(b == 0){
    b = brecycle();
    // The reserved buffer is private until it is published in the new bucket.
    b->dev = dev;
    b->blockno = blockno;
    b->valid = 0;
    acquire(&bucket->lock);
    b->next = bucket->head;
    bucket->head = b;
    release(&bucket->lock);
  }
  release(&bcache.evict);

  acquiresleep(&b->lock);
  return b;
}

// Return a locked buf with the contents of the indicated block.
struct buf*
bread(uint dev, uint blockno)
{
  struct buf *b;

  b = bget(dev, blockno);
  if(!b->valid) {
    virtio_disk_rw(b, 0);
    b->valid = 1;
  }
  return b;
}

// Write b's contents to disk.  Must be locked.
void
bwrite(struct buf *b)
{
  if(!holdingsleep(&b->lock))
    panic("bwrite");
  virtio_disk_rw(b, 1);
}

// Release a locked buffer.
// Record when it becomes recyclable without maintaining a global LRU list.
void
brelse(struct buf *b)
{
  if(!holdingsleep(&b->lock))
    panic("brelse");

  releasesleep(&b->lock);

  struct bucket *bucket = bucketfor(b->blockno);
  acquire(&bucket->lock);
  b->refcnt--;
  if(b->refcnt == 0)
    b->lastuse = __atomic_load_n(&ticks, __ATOMIC_RELAXED);
  release(&bucket->lock);
}

void
bpin(struct buf *b) {
  struct bucket *bucket = bucketfor(b->blockno);
  acquire(&bucket->lock);
  b->refcnt++;
  release(&bucket->lock);
}

void
bunpin(struct buf *b) {
  struct bucket *bucket = bucketfor(b->blockno);
  acquire(&bucket->lock);
  b->refcnt--;
  if(b->refcnt == 0)
    b->lastuse = __atomic_load_n(&ticks, __ATOMIC_RELAXED);
  release(&bucket->lock);
}


