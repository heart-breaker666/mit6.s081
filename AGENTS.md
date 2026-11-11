# xv6 实验协作约定

## 任务范围

- 本仓库用于学习 MIT 6.S081 **2020 年版** xv6 RISC-V 实验。
- 用户授权你在需要时自主联网查阅教材、实验题目和相关官方资料，无需让用户复制内容或再次确认是否可以查资料。
- 这份约定只授权自主查阅资料，不代表要求你自动完成实验。只有用户提出具体实现、修复或其他修改任务时，才执行对应修改。
- 用户提问或要求讲解时，围绕问题提供说明；不要自行实现当前实验、切换分支或推进下一实验。

## 资料来源

- 中文教材：<https://github.com/zhenyu-zang/xv6-riscv-book-Chinese/tree/main/>
  - 各章位于仓库根目录的 `Chapter-1.md` 至 `Chapter-9.md`。
  - 例如页表章节：<https://github.com/zhenyu-zang/xv6-riscv-book-Chinese/blob/main/Chapter-3.md>。
  - 网页无法读取时，可通过可用的 GitHub 工具读取相应文件，或使用原始文本地址，例如：<https://raw.githubusercontent.com/zhenyu-zang/xv6-riscv-book-Chinese/main/Chapter-3.md>。
- 官方实验目录：<https://pdos.csail.mit.edu/6.S081/2020/labs/>
  - 实验页面格式：`https://pdos.csail.mit.edu/6.S081/2020/labs/<lab>.html`。
  - 实验标识包括 `util`、`syscall`、`pgtbl`、`traps`、`lazy`、`cow`、`thread`、`lock`、`fs`、`mmap`、`net`。
- 官方课程安排：<https://pdos.csail.mit.edu/6.S081/2020/schedule.html>
- 官方英文教材（2020 rev1）：<https://pdos.csail.mit.edu/6.S081/2020/xv6/book-riscv-rev1.pdf>

## 查阅方式

1. 先结合用户当前问题、`README.md`、`conf/lab.mk` 和当前 Git 分支确定涉及的实验；不要仅凭分支推断用户要求完成整个实验。
2. 需要实验内容时，自主打开对应的 **2020 年官方实验页面**，核对目标、限制、提示、问答和验证要求。
3. 需要原理说明时，自主阅读中文教材相关章节，并结合本地源码核对函数、数据结构和行为。
4. 实验任务以 2020 年官方页面为准，实现细节以本地对应版本源码为准；教材与源码有差异时说明差异，避免套用其他年份的实验要求。
5. 在回答中给出实际使用的相关章节或实验页面链接，便于用户继续阅读。
6. 资料访问失败时，尝试同一来源的其他可用读取方式；仍无法访问时如实说明，不要声称已阅读，也不要把未经核对的记忆当作实验原文。
