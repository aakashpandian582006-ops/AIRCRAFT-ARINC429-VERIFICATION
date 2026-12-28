<div align="center">

<!-- Animated Steel-Blue Header (Calm Aerospace Precision) -->
<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=700&size=26&duration=2800&pause=1000&color=38BDF8&background=0D111700&center=true&vCenter=true&width=820&lines=AIRCRAFT+ARINC+429+VERIFICATION+BENCH;Deterministic+C11+Decoder+%E2%80%A2+Independent+Python+Oracle;Traceable+V%26V+%E2%80%A2+Sanitizers+%E2%80%A2+CI+Evidence" alt="Header" />

<p>
  <img src="https://img.shields.io/badge/RELEASE-v1.1.0-10B981?style=for-the-badge&logo=git&logoColor=white&labelColor=0F172A" alt="Release v1.1.0" />
  <img src="https://img.shields.io/badge/C11-STRICT%20(-Werror)-0284C7?style=for-the-badge&logo=c&logoColor=white&labelColor=0F172A" alt="C11" />
  <img src="https://img.shields.io/badge/ORACLE-PYTHON%20DIFF-0369A1?style=for-the-badge&logo=python&logoColor=white&labelColor=0F172A" alt="Python Oracle" />
  <img src="https://img.shields.io/badge/SANITIZERS-ASan%20%7C%20UBSan-334155?style=for-the-badge&labelColor=0F172A" alt="ASan UBSan" />
  <img src="https://img.shields.io/badge/COVERAGE-llvm--cov-0F766E?style=for-the-badge&labelColor=0F172A" alt="llvm-cov" />
</p>

<!-- Optional: Add assets/hud-banner.jpg to repo first, then uncomment -->
<!-- <img src="assets/hud-banner.jpg" alt="Cockpit HUD Reference" width="100%" /> -->

</div>

> ℹ️ **Scope & Engineering Boundaries:** Software-only educational verification bench. **Not** connected to aircraft hardware, **no** physical ARINC 429 electrical bus signaling, and **not** formally certified to DO-178C. Host-vs-wire bit-ordering assumptions are explicitly documented in [`docs/interface_specification.md`](docs/interface_specification.md).

---

## ✈️ Executive Summary (For Engineering Managers)

**`AIRCRAFT-ARINC429-VERIFICATION`** demonstrates how safety-minded software verification works in practice: isolating a hardened **C11 32-bit ARINC 429 word decoder** behind strict compiler gates, validating it against an **independent Python differential oracle**, and preserving **end-to-end auditability** across commits, defects, and CI runs.

Rather than relying on "it compiles on my laptop," every release (`v1.0.0` → `v1.1.0`) ties requirements directly to test IDs, sanitizer checks, coverage artifacts, and closed defect records.

---

## 🧭 End-to-End Verification Architecture

```text
  [ 32-bit ARINC 429 Input Word ]
                 │
       ┌─────────┴─────────┐
       ▼                   ▼
┌─────────────┐     ┌─────────────────────────┐
│ C11 Decoder │     │ Independent Python      │
│ • -Werror   │     │ Oracle (pytest)         │
│ • ASan/UBSan│     │ • Differential checks   │
└──────┬──────┘     │ • Fault injection       │
       │            └────────────┬────────────┘
       └─────────┬─────────────────┘
                 ▼
  [ Exact Field & Parity Comparison ]
                 │
                 ▼
  [ Audit Trail: JUnit XML • llvm-cov • Traceability CSV • Defect Log ]
