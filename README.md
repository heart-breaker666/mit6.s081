# Lab 6 · Copy-on-write fork

## 实验介绍

为 `fork()` 实现写时复制（COW），让父子进程先共享物理页，在真正写入时才产生副本，减少紧接着执行 `exec()` 等场景中的无效内存复制。

## 实验要求

- 创建子进程时共享用户物理页，通过写保护捕获需要复制的页面。
- 在用户缺页和内核 `copyout()` 写入时处理 COW。
- 维护物理页引用计数，最后一个引用释放后才能回收页面。

## 实现思路

- **共享映射**：修改 `uvmcopy()`，让父子页表指向同一物理页；仅对原本可写的页面清除 `PTE_W` 并设置 `PTE_COW`，普通只读页保持只读。
- **按需复制**：捕获 COW 页面异常，分配并复制新页后恢复写权限；若原页只剩一个引用，直接复用该页，省去复制。
- **引用管理**：以物理页号索引引用计数数组，在分配、共享和释放时更新计数，并用锁保护；`copyout()` 复用同一套 COW 处理逻辑。

## 代码入口

[vm.c](kernel/vm.c) · [trap.c](kernel/trap.c) · [kalloc.c](kernel/kalloc.c) · [riscv.h](kernel/riscv.h)

资料：[2020 官方题目](https://pdos.csail.mit.edu/6.S081/2020/labs/cow.html) · [Miigon 参考笔记](https://blog.miigon.net/posts/s081-lab6-copy-on-write-fork/) · [实验总览](https://github.com/heart-breaker666/mit6.s081/blob/main/README.md)
