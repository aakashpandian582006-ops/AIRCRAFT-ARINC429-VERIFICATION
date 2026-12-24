# Aircraft ARINC 429 Interface Verification Test Bench

Software-only educational verification bench for a 32-bit ARINC 429 receiver decoder in hardened C11 with an independent Python `pytest` oracle.

> Scope: Educational simulation only. Not connected to aircraft hardware, no physical ARINC 429 electrical signaling, and not formally certified to DO-178C.

## Security & V&V Highlights
- Strict C11 flags (`-Wall -Wextra -Werror -Wpedantic -Wshadow -Wconversion -Wformat=2`), stack protector, ASan/UBSan.
- Traceability matrix (`docs/traceability_matrix.csv`), defect log (`docs/defect_log.csv`), and JUnit XML (`reports/junit.xml`).
- Run `./scripts/verify.sh` to reproduce build and tests.
