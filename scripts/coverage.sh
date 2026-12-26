#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p build/cov
cp src/cli_decode build/cov/cli_decode.orig
cleanup() { mv build/cov/cli_decode.orig src/cli_decode 2>/dev/null || true; }
trap cleanup EXIT
clang -std=c11 -Wall -Wextra -Werror -fprofile-instr-generate -fcoverage-mapping src/arinc429.c src/cli_decode.c -o src/cli_decode
LLVM_PROFILE_FILE=build/cov/default.profraw .venv/bin/python -m pytest -q
xcrun llvm-profdata merge -sparse build/cov/default.profraw -o build/cov/default.profdata
xcrun llvm-cov report src/cli_decode -instr-profile=build/cov/default.profdata src/arinc429.c
