struct buf {
  int valid;   // has data been read from disk?
  int disk;    // does disk "own" buf?
  uint dev;
  uint blockno;
  struct sleeplock lock;
  uint refcnt;
  uint lastuse;     // ticks when the last reference was released
  struct buf *next; // hash bucket list (or unused list before first use)
  uchar data[BSIZE];
};

