# Lab 9 · File system

## 实验介绍

扩展 xv6 文件系统的文件寻址能力与路径语义：通过二级间接索引支持更大的文件，并增加能够指向目标路径的符号链接。

## 实验要求

- 在不扩大磁盘 inode 的前提下支持二级间接块，并在截断文件时回收数据块与索引块。
- 新增 `symlink()` 和 `O_NOFOLLOW`，让 `open()` 能跟随多级符号链接，并拒绝循环或过深的链接。

## 实现思路

- **大文件寻址**：将 inode 改为 11 个直接块、一个一级间接块和一个二级间接块；`bmap()` 按文件逻辑块号逐层定位，并按需分配索引块和数据块。
- **资源回收**：扩展 `itrunc()`，从数据块到各级索引块依次释放，清除 inode 中的块地址。
- **符号链接**：用独立 inode 类型保存目标路径；`open()` 逐级读取目标并重新查找，通过深度上限阻止循环，设置 `O_NOFOLLOW` 时直接打开链接本身。

## 代码入口

[fs.c](kernel/fs.c) · [fs.h](kernel/fs.h) · [sysfile.c](kernel/sysfile.c) · [fcntl.h](kernel/fcntl.h)

资料：[2020 官方题目](https://pdos.csail.mit.edu/6.S081/2020/labs/fs.html) · [Miigon 参考笔记](https://blog.miigon.net/posts/s081-lab9-file-system/) · [实验总览](https://github.com/heart-breaker666/mit6.s081/blob/main/README.md)
