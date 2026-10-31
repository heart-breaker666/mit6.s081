#!/usr/bin/env bash
# Source this file before running the original 2020 grading scripts.
if [[ "${BASH_SOURCE[0]}" == "$0" ]]; then
  printf '%s\n' 'Run this script with: source env.sh' >&2
  exit 1
fi

_MIT6S081_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
case ":$PATH:" in
  *":$_MIT6S081_DIR/.tools/bin:"*) ;;
  *) export PATH="$_MIT6S081_DIR/.tools/bin:$PATH" ;;
esac
unset _MIT6S081_DIR
