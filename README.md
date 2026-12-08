# MIT 6.S081 2020 · xv6 RISC-V

基于 MIT 6.S081 2020 年版 xv6 实现的操作系统实验项目，涵盖系统调用、虚拟内存、异常与中断、多线程、锁优化、文件系统和网卡驱动。

各实验保存在独立分支中。点击实验名称，可以查看该实验的要求、实现思路和代码入口。

## 实验索引

| 实验 | 实现内容 | 分支 |
| --- | --- | --- |
| [Lab 1 · Unix utilities](https://github.com/heart-breaker666/mit6.s081/blob/util/README.md) | 五个 Unix 工具：进程创建、管道通信、素数筛与目录遍历 | `util` |
| [Lab 2 · System calls](https://github.com/heart-breaker666/mit6.s081/blob/syscall/README.md) | 按进程跟踪系统调用，查询空闲内存与进程数量 | `syscall` |
| [Lab 3 · Page tables](https://github.com/heart-breaker666/mit6.s081/blob/pgtbl/README.md) | 页表打印、每进程内核页表，以及用户数据复制路径调整 | `pgtbl` |
| [Lab 4 · Traps](https://github.com/heart-breaker666/mit6.s081/blob/traps/README.md) | 内核栈回溯、用户态周期回调与上下文恢复 | `traps` |
| [Lab 5 · Lazy allocation](https://github.com/heart-breaker666/mit6.s081/blob/lazy/README.md) | 延迟分配用户堆内存，通过缺页异常按需建立映射 | `lazy` |
| [Lab 6 · Copy-on-write fork](https://github.com/heart-breaker666/mit6.s081/blob/codex/cow/README.md) | 共享物理页、写时复制与物理页引用计数 | `codex/cow` |
| [Lab 7 · Multithreading](https://github.com/heart-breaker666/mit6.s081/blob/codex/thread/README.md) | 用户线程切换、分桶锁哈希表与同步屏障 | `codex/thread` |
| [Lab 8 · Parallelism / locking](https://github.com/heart-breaker666/mit6.s081/blob/codex/lock/README.md) | 每 CPU 空闲页链表、批量偷页与哈希分桶块缓存 | `codex/lock` |
| [Lab 9 · File system](https://github.com/heart-breaker666/mit6.s081/blob/codex/fs/README.md) | 二级间接块扩展大文件，新增符号链接与链接解析 | `codex/fs` |
| [Lab 10 · Memory-mapped files](https://github.com/heart-breaker666/mit6.s081/blob/codex/mmap/README.md) | VMA 管理、文件页按需加载、解除映射与共享映射写回 | `codex/mmap` |
| [Lab 11 · Networking](https://github.com/heart-breaker666/mit6.s081/blob/codex/net/README.md) | E1000 网卡的 DMA 描述符环、发送与中断接收 | `codex/net` |

## 项目组织

- `kernel/`：系统调用、进程、内存、文件系统与设备驱动。
- `user/`：用户程序及用户态线程实现。
- `notxv6/`：thread 分支中的宿主机 Pthreads 练习。
- `conf/lab.mk`：当前分支对应的实验标识。

## 参考资料

- [MIT 6.S081 2020 官方课程与实验](https://pdos.csail.mit.edu/6.S081/2020/schedule.html)
- [xv6 教材：2020 rev1](https://pdos.csail.mit.edu/6.S081/2020/xv6/book-riscv-rev1.pdf)
- [Miigon 的 MIT 6.S081 笔记](https://blog.miigon.net/categories/mit6-s081/)：学习实现时参考的思路，各实验 README 附对应文章。

原始 xv6 代码的许可说明见 [LICENSE](LICENSE)。
