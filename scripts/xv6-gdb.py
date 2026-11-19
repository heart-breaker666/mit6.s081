"""User breakpoints for the MIT 6.S081 2020 RISC-V kernel (GDB Python)."""

import os
from pathlib import Path
import re
import shutil
import subprocess

import gdb


ROOT = Path(__file__).resolve().parents[1]
USER_BREAKPOINTS = []
KERNEL_HOOKS = []
USER_SYMBOLS = None
BREAKPOINT_HANDLERS = {}
STOPPED_PROGRAM = None
PROCESSES = {}


def disassembly(binary):
    """Read the ELF on disk, even before its user addresses are mapped."""
    objdump = os.environ.get("XV6_OBJDUMP")
    if not objdump:
        for prefix in ("riscv64-unknown-elf-", "riscv64-linux-gnu-",
                       "riscv64-unknown-linux-gnu-"):
            objdump = shutil.which(prefix + "objdump")
            if objdump:
                break
    if not objdump:
        raise gdb.GdbError("RISC-V objdump not found; set XV6_OBJDUMP.")
    result = subprocess.run(
        [objdump, "-d", str(binary)], stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, text=True,
    )
    if result.returncode:
        raise gdb.GdbError(result.stderr.strip())
    functions, instructions = {}, {}
    function = None
    for line in result.stdout.splitlines():
        match = re.match(r"^([0-9a-f]+) <([^>]+)>:", line)
        if match:
            function = match[2]
            functions[function] = int(match[1], 16)
        match = re.match(r"\s*([0-9a-f]+):\s+([0-9a-f]+)\s+(\S+)", line)
        if match:
            instructions[int(match[1], 16)] = (
                len(match[2]) // 2, match[3], function,
            )
    return functions, instructions


def address_of(location, functions, instructions):
    location = location.lstrip("*")
    if location.endswith(":ecall"):
        function = location[:-6]
        if function not in functions:
            raise gdb.GdbError("Function not found: " + function)
        for address, (_, opcode, owner) in instructions.items():
            if owner == function and opcode == "ecall":
                return address
        raise gdb.GdbError("No ecall in " + function)
    if location.startswith("0x") or location.isdigit():
        address = int(location, 0)
    else:
        name, separator, offset = location.partition("+")
        if name not in functions:
            raise gdb.GdbError("Function not found: " + name)
        address = functions[name] + (int(offset, 0) if separator else 0)
    if address not in instructions:
        raise gdb.GdbError("Not an instruction address: 0x{:x}".format(address))
    return address


def qemu_breakpoint(cls, address, *args):
    # GDB 9.2 reads instructions again when inserting/reinserting breakpoints,
    # so keep auto detection off throughout user debugging. QEMU's hardware
    # breakpoints compare PCs; the 2-byte kind also works on 4-byte instructions.
    gdb.execute("set riscv use-compressed-breakpoints on", to_string=True)
    return cls(address, *args)


def current_process():
    # Called only at kernel hooks, where tp is the hart ID and kernel memory
    # is mapped. Never call a function in the guest to obtain myproc().
    hart = int(gdb.parse_and_eval("$tp"))
    return gdb.parse_and_eval("cpus[{}].proc".format(hart)).dereference()


class TrackedBreakpoint:
    def __init__(self, address):
        # GDB 9.2 supports hbreak but cannot construct a hardware breakpoint
        # through gdb.Breakpoint. Use the CLI and a Python condition instead.
        gdb.execute("hbreak *0x{:x}".format(address), to_string=True)
        self.number = int(gdb.parse_and_eval("$bpnum"))
        BREAKPOINT_HANDLERS[self.number] = self
        gdb.execute("condition {0} $xv6_bp({0})".format(self.number), to_string=True)

    def is_valid(self):
        # GDB 9.2 also omits hardware breakpoints from gdb.breakpoints().
        listing = gdb.execute("info breakpoints {}".format(self.number), to_string=True)
        return bool(re.search(r"(?m)^\s*{}\s".format(self.number), listing))


class DispatchBreakpoint(gdb.Function):
    def __init__(self):
        super().__init__("xv6_bp")

    def invoke(self, number):
        return BREAKPOINT_HANDLERS[int(number)].stop()


class ExecReturned(TrackedBreakpoint):
    def stop(self):
        try:
            if int(gdb.parse_and_eval("$a0")) & (1 << 63):
                return False  # A failed exec keeps the old address space.
            proc = current_process()
            pid = int(proc["pid"])
            name = proc["name"].string()
            satp = (8 << 60) | (int(proc["pagetable"]) >> 12)
            PROCESSES[pid] = (name, satp)
            return False
        except gdb.error as error:
            gdb.write("xv6: could not track exec: {}\n".format(error), gdb.STDERR)
            return True


class ProcessExit(TrackedBreakpoint):
    def stop(self):
        try:
            pid = int(current_process()["pid"])
            PROCESSES.pop(pid, None)
            return False
        except gdb.error as error:
            gdb.write("xv6: could not track exit: {}\n".format(error), gdb.STDERR)
            return True


def install_kernel_hooks():
    if KERNEL_HOOKS and all(hook.is_valid() for hook in KERNEL_HOOKS):
        return
    for hook in KERNEL_HOOKS:
        if hook.is_valid():
            gdb.execute("delete {}".format(hook.number), to_string=True)
    KERNEL_HOOKS.clear()
    PROCESSES.clear()
    functions, instructions = disassembly(ROOT / "kernel/kernel")
    returns = [address for address, (_, opcode, owner) in instructions.items()
               if owner == "exec" and opcode == "ret"]
    if not returns or "exit" not in functions:
        raise gdb.GdbError("Cannot find kernel exec/exit; rebuild kernel/kernel.")
    for address in returns:
        KERNEL_HOOKS.append(qemu_breakpoint(
            ExecReturned, address))
    address = functions["exit"]
    KERNEL_HOOKS.append(qemu_breakpoint(
        ProcessExit, address))


class UserBreakpoint(TrackedBreakpoint):
    def __init__(self, address, program):
        self.program = program
        super().__init__(address)

    @property
    def processes(self):
        return {pid: satp for pid, (name, satp) in PROCESSES.items()
                if name == self.program}

    def stop(self):
        global STOPPED_PROGRAM
        # GDB 9.2 exposes this CSR as a signed integer; Sv39 sets bit 63.
        satp = int(gdb.parse_and_eval("$satp")) & ((1 << 64) - 1)
        for pid, expected in self.processes.items():
            if satp == expected:
                gdb.write("xv6: {} (pid {})\n".format(self.program, pid))
                STOPPED_PROGRAM = self.program
                return True
        return False


def select_user_symbols(program):
    global USER_SYMBOLS
    if program == USER_SYMBOLS:
        return
    if USER_SYMBOLS:
        gdb.execute('remove-symbol-file "{}"'.format(
            ROOT / "user" / ("_" + USER_SYMBOLS)), to_string=True)
    gdb.execute('add-symbol-file "{}" 0'.format(
        ROOT / "user" / ("_" + program)), to_string=True)
    USER_SYMBOLS = program


def load_user_symbols(event):
    # Symbol changes belong in a stop event, not a breakpoint condition.
    global STOPPED_PROGRAM
    program, STOPPED_PROGRAM = STOPPED_PROGRAM, None
    if program and program != USER_SYMBOLS:
        select_user_symbols(program)
        gdb.execute("frame")


class UBreak(gdb.Command):
    """Break in a user program after its next successful exec.

    ubreak PROGRAM [LOCATION]
    LOCATION: main (default), 0x8, main+8, or write:ecall.
    Run PROGRAM in the xv6 console after setting the breakpoint.
    Manage these breakpoints with info breakpoints, disable, and delete.
    """

    def __init__(self):
        super().__init__("ubreak", gdb.COMMAND_BREAKPOINTS)

    def invoke(self, argument, from_tty):
        self.dont_repeat()
        args = gdb.string_to_argv(argument)
        run = bool(args and args[0] == "--run")
        if run:
            args = args[1:]
        if not 1 <= len(args) <= 2:
            raise gdb.GdbError("Usage: ubreak PROGRAM [main|0xADDR|FUNCTION:ecall]")
        program = args[0]
        if not re.fullmatch(r"[A-Za-z0-9_-]{1,15}", program):
            raise gdb.GdbError("Use the xv6 program name (e.g. bttest), max 15 characters.")
        binary = ROOT / "user" / ("_" + program)
        if not binary.is_file():
            raise gdb.GdbError("Missing {}; run make qemu-gdb first.".format(binary))
        location = args[1] if len(args) == 2 else "main"
        try:
            functions, instructions = disassembly(binary)
            address = address_of(location, functions, instructions)
        except ValueError as error:
            raise gdb.GdbError("Invalid location: {} ({})".format(location, error))
        install_kernel_hooks()
        select_user_symbols(program)
        bp = qemu_breakpoint(UserBreakpoint, address, program)
        USER_BREAKPOINTS.append(bp)
        gdb.write("xv6: breakpoint {}: {} {} @ 0x{:x}\n".format(
            bp.number, program, location, address))
        if bp.processes:
            gdb.write("xv6: active for running '{}'; continue to resume.\n".format(program))
        else:
            gdb.write("xv6: {}run '{}' in the xv6 console.\n".format(
                "" if run else "continue, then ", program))
        if run:
            gdb.execute("continue")


DispatchBreakpoint()
UBreak()
gdb.events.stop.connect(load_user_symbols)
