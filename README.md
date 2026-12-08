# Lab 10 · Memory-mapped files

## 实验介绍

实现文件映射版本的 `mmap()` 和 `munmap()`，让用户程序通过访问虚拟内存读写文件，并将文件加载推迟到首次访问对应页面时。

## 实验要求

- 支持实验规定的文件映射子集，记录映射区域、按需加载文件页，并支持从区域头部、尾部或整体解除映射。
- 区分 `MAP_SHARED` 写回和 `MAP_PRIVATE` 私有修改，处理 `fork()` 继承与进程回收。

## 实现思路

- **区域管理**：在进程中维护 VMA 数组，记录地址、长度、文件、偏移和保护属性；从高地址向下安排映射，增加文件引用计数，关闭原文件描述符后仍可访问映射。
- **缺页加载**：`mmap()` 只登记 VMA；访问触发缺页时查找所属区域，分配清零页，从对应文件偏移读取内容并建立映射。
- **解除与写回**：`munmap()` 移除页映射并调整 VMA 范围；对 `MAP_SHARED` 的脏页按映射范围写回文件，完整解除后释放文件引用。
- **进程生命周期**：`fork()` 复制 VMA 元数据和文件引用，子进程首次访问时重新加载；进程回收时清理映射页并执行必要的写回。

## 代码入口

[proc.h](kernel/proc.h) · [sysfile.c](kernel/sysfile.c) · [trap.c](kernel/trap.c) · [vm.c](kernel/vm.c) · [proc.c](kernel/proc.c)

资料：[2020 官方题目](https://pdos.csail.mit.edu/6.S081/2020/labs/mmap.html) · [Miigon 参考笔记](https://blog.miigon.net/posts/s081-lab10-mmap/) · [实验总览](https://github.com/heart-breaker666/mit6.s081/blob/main/README.md)
