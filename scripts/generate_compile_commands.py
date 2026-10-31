#!/usr/bin/env python3
"""Generate xv6 editor configuration from Makefile commands without building."""

import json
from pathlib import Path
import shlex
import shutil
import subprocess


def main():
    lab_dir = Path(__file__).resolve().parents[1]
    result = subprocess.run(
        ["make", "--no-print-directory", "-B", "-n", "kernel/kernel", "fs.img"],
        cwd=lab_dir,
        check=True,
        stdout=subprocess.PIPE,
        text=True,
    )
    commands = {}
    for line in result.stdout.splitlines():
        arguments = shlex.split(line)
        if not arguments or not Path(arguments[0]).name.endswith(("gcc", "g++")):
            continue
        sources = [arg for arg in arguments[1:] if arg.endswith((".c", ".S"))]
        if not sources:
            continue
        compiler = shutil.which(arguments[0])
        if compiler is None:
            raise RuntimeError("Compiler not found: " + arguments[0])
        arguments[0] = compiler
        for source in sources:
            source_path = (lab_dir / source).resolve()
            commands[str(source_path)] = {
                "directory": str(lab_dir),
                "file": str(source_path),
                "arguments": arguments,
            }

    if not commands:
        raise RuntimeError("No compile commands found in Makefile output")
    output = lab_dir / "compile_commands.json"
    output.write_text(json.dumps(list(commands.values()), indent=2) + "\n")
    print("Generated {} compile commands: {}".format(len(commands), output))


if __name__ == "__main__":
    main()
