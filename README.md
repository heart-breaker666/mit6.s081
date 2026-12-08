# Lab 5 · Lazy allocation

## 实验介绍

将用户堆内存改为按需分配：申请地址空间时只记录范围，真正访问时再分配物理页，减少申请大块但未实际使用的内存带来的开销。

## 实验要求

- 移除 `sbrk()` 扩堆时的立即分配，在合法缺页时分配并映射物理页。
- 兼顾缩堆、`fork()`、内核访问用户缓冲区等场景，并处理非法访问和内存不足。

## 实现思路

- **延迟分配**：`sbrk()` 增长时只更新进程大小，缩小时回收对应页面。
- **缺页处理**：通过 `scause` 和 `stval` 判断访问异常与地址，检查申请范围和映射状态，再分配清零页并建立页表映射。
- **稀疏地址空间**：让 `uvmunmap()` 和 `uvmcopy()` 跳过尚未分配的页面，使解除映射和创建子进程能够处理页表空洞。
- **内核拷贝**：在 `copyin()`、`copyout()` 中加入按需分配入口，支持将延迟分配的地址作为系统调用缓冲区。

## 代码入口

[sysproc.c](kernel/sysproc.c) · [trap.c](kernel/trap.c) · [vm.c](kernel/vm.c)

资料：[2020 官方题目](https://pdos.csail.mit.edu/6.S081/2020/labs/lazy.html) · [Miigon 参考笔记](https://blog.miigon.net/posts/s081-lab5-lazy-page-allocation/) · [实验总览](https://github.com/heart-breaker666/mit6.s081/blob/main/README.md)
