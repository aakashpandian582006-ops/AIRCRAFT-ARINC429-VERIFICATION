#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p build/cov
clang -std=c11 -Wall -Wextra -Werror -fprofile-instr-generate -fcoverage-mapping src/arinc429.c src/cli_decode.c -o build/cov/cli_decode
LLVM_PROFILE_FILE=build/cov/default.profraw .venv/bin/python -m pytest -q
xcrun llvm-profdata merge -sparse build/cov/default.profraw -o build/cov/default.profdata
xcrun llvm-cov report build/cov/cli_decode -instr-profile=build/cov/default.profdata src/arinc429.c
