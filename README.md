# ✈️ `AIRCRAFT-ARINC429-VERIFICATION`

> **Safety-Minded Software Verification Bench for 32-Bit ARINC 429 Word Decoding**  
> *Hardened C11 Decoder • Independent Python Differential Oracle • Auditable V&V Artifacts*

[![CI](https://github.com/aakashpandian582006-ops/AIRCRAFT-ARINC429-VERIFICATION/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/aakashpandian582006-ops/AIRCRAFT-ARINC429-VERIFICATION/actions/workflows/verify.yml)
[![Release](https://img.shields.io/badge/release-v1.1.0-0f766e?style=for-the-badge)](.)
[![Oracle](https://img.shields.io/badge/oracle-pytest%20%7C%2021%20passed-1e3a8a?style=for-the-badge)](.)
[![Sanitizers](https://img.shields.io/badge/sanitizers-ASan%20%7C%20UBSan-334155?style=for-the-badge)](.)
[![Coverage](https://img.shields.io/badge/coverage-llvm--cov-475569?style=for-the-badge)](.)

> **Scope & Engineering Boundaries:** Software-only verification bench for educational and portfolio demonstration. **Not** connected to live aircraft hardware, **not** carrying physical ARINC 429 electrical bus signaling, and **not** formally certified to DO-178C. Host-vs-wire bit-ordering assumptions are documented in [`docs/interface_specification.md`](docs/interface_specification.md).

---

## 🎯 Executive Summary (For Engineering Managers)

`AIRCRAFT-ARINC429-VERIFICATION` demonstrates how avionics-style **Verification & Validation (V&V)** operates beyond *"it compiles on my laptop"*:

* **Fail-Closed Decoder Gate:** Isolates a hardened **C11 32-bit ARINC 429 decoder** behind strict compiler warnings (`-Werror`) and sanitizer instrumentation (ASan/UBSan).
* **Independent Cross-Checking:** Validates C11 outputs against an independent **Python `pytest` differential oracle** (currently **21/21 passing**).
* **Change-Control Traceability:** Links requirements (`REQ-001`–`REQ-006`) to test IDs (`TC-001`–`TC-007`), CI evidence (`reports/junit.xml`), and closed defect records (`DEF-001`).

---

## 🧭 End-to-End Verification Architecture

```text
┌────────────────────────┐
│ 32-bit ARINC 429 Input │
└───────────┬────────────┘
            │
     ┌──────┴──────┐
     ▼             ▼
┌─────────┐   ┌───────────────────────┐
│ C11     │   │ Python Differential   │
│ Decoder │   │ Oracle (pytest)       │
│ •-Werror│   │ • Field & parity diff │
│ •ASan/  │   │ • Fault injection     │
│  UBSan  │   └───────────┬───────────┘
└────┬────┘               │
     └─────────┬──────────┘
               ▼
┌──────────────────────────────┐
│ Exact Field & Parity Check   │
└──────────────┬───────────────┘
               ▼
┌────────────────────────────────────────────────┐
│ Audit Trail: JUnit XML • llvm-cov • CSV Logs   │
└────────────────────────────────────────────────┘
```

---

## 📋 Requirements Traceability Snapshot

| Req ID | Verification Scope | Method | Test IDs | Status | Evidence |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `REQ-001` | 8-bit Label extraction (bits 1–8) | Unit + Differential Oracle (`pytest`) | `TC-001` | `VERIFIED` | `reports/junit.xml` |
| `REQ-002` | 2-bit SDI extraction (bits 9–10) | Unit + Differential Oracle (`pytest`) | `TC-002` | `VERIFIED` | `reports/junit.xml` |
| `REQ-003` | 19-bit Data extraction (bits 11–29) | Unit + Differential Oracle (`pytest`) | `TC-003` | `VERIFIED` | `reports/junit.xml` |
| `REQ-004` | 2-bit SSM extraction (bits 30–31) | Unit + Differential Oracle (`pytest`) | `TC-004` | `VERIFIED` | `reports/junit.xml` |
| `REQ-005` | Odd-parity check & fault detection | Unit + Fault Injection (`pytest`) | `TC-005`, `TC-006` | `VERIFIED` | `reports/junit.xml` |
| `REQ-006` | Invalid input & error handling | Unit + Sanitizer (ASan/UBSan) | `TC-007` | `VERIFIED` | `reports/junit.xml` |

Full matrix: [`docs/traceability_matrix.csv`](docs/traceability_matrix.csv)

---

## 🛠️ Defect & Change-Control Log

| Defect ID | Commits | Severity | Summary | Root Cause & Fix | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `DEF-001` | `e4a7c34` → `27bd35f` | Medium | `clang -Werror` failed on undeclared `NULL` | Added `#include <stddef.h>`; re-verified under `TC-007` / CI build | `CLOSED` |

Full log: [`docs/defect_log.csv`](docs/defect_log.csv)

---

## 📂 Repository Structure

```text
AIRCRAFT-ARINC429-VERIFICATION/
├── .github/                  # CI verification gates
├── assets/                   # Reserved for verified diagrams/media
├── docs/
│   ├── interface_specification.md
│   ├── requirements.md
│   ├── traceability_matrix.csv
│   └── defect_log.csv
├── reports/                  # JUnit XML & verification artifacts
├── scripts/                  # Build & runner helpers
├── src/                      # Hardened C11 decoder implementation
└── tests/                    # Differential & fault-injection pytest suite
```

---

## 🚀 Local Verification & Reproduction

```bash
source .venv/bin/activate
pytest -q
```

<details>
<summary>Inspect CSV evidence directly in terminal</summary>

```bash
cat docs/traceability_matrix.csv
cat docs/defect_log.csv
```
</details>
---

## 🔬 Verification Gates & CI Discipline

* **Compiler Gate:** Strict C11 builds (`-Werror`) to block warning drift.
* **Sanitizer Gate:** ASan and UBSan checks on decoder execution.
* **Differential Oracle:** Independent Python `pytest` suite (21/21 passing).
* **Audit Trail:** `reports/junit.xml`, `llvm-cov`, and CSV logs in `docs/`.

## 🧩 Specs & Boundaries

* Interface contract: [`docs/interface_specification.md`](docs/interface_specification.md)
* Requirements baseline: [`docs/requirements.md`](docs/requirements.md)
* **Boundaries:** Software-only bench (no live ARINC 429 bus/hardware); **not** DO-178C certified or affiliated with Airbus.
