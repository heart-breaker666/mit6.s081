# Lab 7 · Multithreading

## 实验介绍

实现用户态线程上下文切换，并通过宿主机上的 Pthreads 练习并发哈希表和同步屏障，分别处理执行流切换、共享数据互斥和多线程协调。

## 实验要求

- 补全用户线程的创建、调度和寄存器保存恢复。
- 修复并发哈希表插入时的数据丢失，并允许不同桶上的操作并行执行。
- 实现可重复使用的 barrier，让每轮所有线程到齐后再继续执行。

## 实现思路

- **用户线程**：为每个线程保存独立栈和 `context`，在汇编中保存、恢复 `ra`、`sp` 和 callee-saved 寄存器；首次调度通过预设的返回地址进入线程函数，线程主动让出执行权。
- **并发哈希表**：为每个哈希桶设置互斥锁，只保护目标桶的查找与插入，避免全表锁串行化所有写入。
- **同步屏障**：用互斥锁保护到达计数和轮次，未到齐的线程通过条件变量等待；最后一个线程重置计数、推进轮次并广播唤醒。

## 代码入口

[uthread.c](user/uthread.c) · [uthread_switch.S](user/uthread_switch.S) · [ph.c](notxv6/ph.c) · [barrier.c](notxv6/barrier.c)

资料：[2020 官方题目](https://pdos.csail.mit.edu/6.S081/2020/labs/thread.html) · [Miigon 参考笔记](https://blog.miigon.net/posts/s081-lab7-multithreading/) · [实验总览](https://github.com/heart-breaker666/mit6.s081/blob/main/README.md)
