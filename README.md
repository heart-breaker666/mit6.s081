# Lab 8 · Parallelism / locking

## 实验介绍

改造内存分配器和磁盘块缓存，拆分多核共享路径上的全局锁，使常见操作能够并行执行，同时维护资源分配与缓存查找的一致性。

## 实验要求

- 将物理页分配器改为每 CPU 空闲链表，本地不足时从其他 CPU 获取空闲页。
- 优化块缓存的查找与释放路径，降低锁竞争，并保证同一磁盘块只有一份缓存。

## 实现思路

- **内存分配**：每个 CPU 维护独立链表和锁，优先在本地分配、回收；不足时批量从其他 CPU 转移空闲页，减少反复跨 CPU 获取资源的开销。
- **缓存分桶**：按块号组织哈希桶，每桶独立加锁；命中、引用计数更新等常见操作只访问对应桶。
- **缓存替换**：未命中时通过替换锁串行处理，先再次查找目标块，再选择无引用的旧缓存迁移到新桶；用 `lastuse` 记录回收顺序，并重新检查候选状态，避免重复缓存或驱逐正在使用的块。

## 代码入口

[kalloc.c](kernel/kalloc.c) · [bio.c](kernel/bio.c) · [buf.h](kernel/buf.h)

资料：[2020 官方题目](https://pdos.csail.mit.edu/6.S081/2020/labs/lock.html) · [Miigon 参考笔记](https://blog.miigon.net/posts/s081-lab8-locks/) · [实验总览](https://github.com/heart-breaker666/mit6.s081/blob/main/README.md)
