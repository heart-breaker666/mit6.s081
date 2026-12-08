# Lab 11 · Networking

## 实验介绍

补全 E1000 网卡驱动的收发路径，通过内存映射寄存器、DMA 描述符环和硬件中断，让 xv6 与外部主机交换数据包，并接入已有的 ARP、IP、UDP 协议栈。

## 实验要求

- 实现 `e1000_transmit()` 和 `e1000_recv()`，支持发送、接收及描述符环的循环复用。
- 正确交接数据包缓冲区的使用权，避免硬件仍在访问时提前释放，并处理并发发送。

## 实现思路

- **发送**：通过发送尾寄存器定位描述符，检查完成状态后回收旧 `mbuf`，填入新包的地址、长度和命令位，再推进尾指针通知网卡。
- **接收**：中断处理时循环检查已完成的接收描述符，将数据包交给 `net_rx()`，补充新的接收缓冲区并更新环位置，持续处理积压的数据包。
- **并发与资源管理**：用自旋锁保护发送路径；发送缓冲区保留到硬件处理完成，接收缓冲区交给协议栈后由新的 `mbuf` 接替 DMA 接收。

## 代码入口

[e1000.c](kernel/e1000.c) · [e1000_dev.h](kernel/e1000_dev.h) · [net.c](kernel/net.c) · [net.h](kernel/net.h)

资料：[2020 官方题目](https://pdos.csail.mit.edu/6.S081/2020/labs/net.html) · [Miigon 参考笔记](https://blog.miigon.net/posts/s081-lab11-network/) · [实验总览](https://github.com/heart-breaker666/mit6.s081/blob/main/README.md)
