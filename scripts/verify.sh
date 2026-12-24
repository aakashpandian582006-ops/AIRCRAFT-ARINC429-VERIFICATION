#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
clang -std=c11 -Wall -Wextra -Werror -Wpedantic -Wshadow -Wconversion -Wformat=2 -O2 -g -fstack-protector-strong -fsanitize=address,undefined -fno-omit-frame-pointer src/arinc429.c src/cli_decode.c -o src/cli_decode
.venv/bin/python -m pytest -v --junitxml=reports/junit.xml
