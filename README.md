# Lab 3 · Page tables

## 实验介绍

围绕 RISC-V Sv39 三级页表，增加页表调试能力，并为每个进程建立独立的内核页表，让内核复制用户数据时可以使用硬件地址转换。

## 实验要求

- 实现 `vmprint()`，按层级打印有效页表项。
- 为每个进程维护独立内核页表，处理调度切换及资源回收。
- 将用户地址映射同步到对应内核页表，接入 `copyin_new()` 和 `copyinstr_new()`。

## 实现思路

- **页表打印**：递归遍历有效 PTE，区分页表节点和叶子映射，输出层级、索引及物理地址。
- **独立内核页表**：复用公共内核映射，为进程单独分配内核栈；调度时切换 `satp` 并刷新 TLB，回收时区分页表自身与共享物理页。
- **用户数据复制**：把用户页映射到进程的内核页表，清除副本的 `PTE_U`；在 `fork()`、`exec()` 和堆大小变化时同步映射，使复制函数可以直接访问用户虚拟地址。

## 代码入口

[vm.c](kernel/vm.c) · [proc.c](kernel/proc.c) · [exec.c](kernel/exec.c) · [vmcopyin.c](kernel/vmcopyin.c) · [virtio_disk.c](kernel/virtio_disk.c)

资料：[2020 官方题目](https://pdos.csail.mit.edu/6.S081/2020/labs/pgtbl.html) · [Miigon 参考笔记](https://blog.miigon.net/posts/s081-lab3-page-tables/) · [实验总览](https://github.com/heart-breaker666/mit6.s081/blob/main/README.md)
