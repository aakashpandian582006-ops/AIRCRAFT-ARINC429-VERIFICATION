<div align="center">

<!-- Animated HUD Typing Header -->
<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=800&size=28&duration=2800&pause=900&color=00FF66&background=0D111700&center=true&vCenter=true&width=820&lines=AIRCRAFT+ARINC+429+VERIFICATION+BENCH;HARDENED+C11+%E2%80%A2+PYTHON+ORACLE+%E2%80%A2+CI%2FCD;FAIL-CLOSED+%E2%80%A2+AUDITABLE+%E2%80%A2+FAULT-INJECTED" alt="Animated HUD Header" />

<br/>

<!-- Live Status & Tech Badges -->
<p>
  <a href="https://github.com/aakashpandian582006-ops/AIRCRAFT-ARINC429-VERIFICATION/actions">
    <img src="https://img.shields.io/github/actions/workflow/status/aakashpandian582006-ops/AIRCRAFT-ARINC429-VERIFICATION/ci.yml?branch=main&style=for-the-badge&logo=githubactions&logoColor=white&label=CI%20PIPELINE&labelColor=0D1117&color=00FF66" alt="CI Status" />
  </a>
  <a href="https://github.com/aakashpandian582006-ops/AIRCRAFT-ARINC429-VERIFICATION/tags">
    <img src="https://img.shields.io/badge/RELEASE-v1.1.0-00FF66?style=for-the-badge&logo=git&logoColor=white&labelColor=0D1117" alt="Release v1.1.0" />
  </a>
  <img src="https://img.shields.io/badge/C11--Werror-00599C?style=for-the-badge&logo=c&logoColor=white&labelColor=0D1117" alt="C11" />
  <img src="https://img.shields.io/badge/PYTHON-ORACLE-3776AB?style=for-the-badge&logo=python&logoColor=white&labelColor=0D1117" alt="Python Oracle" />
  <img src="https://img.shields.io/badge/ASan%20%7C%20UBSan-ENABLED-FF4B4B?style=for-the-badge&labelColor=0D1117" alt="ASan UBSan" />
  <img src="https://img.shields.io/badge/LLVM--COV-PROFILING-FFD700?style=for-the-badge&labelColor=0D1117" alt="LLVM Cov" />
</p>

<!-- Quick Jump Navigation -->
<p>
  <a href="#-architecture--verification-flow"><strong>🛰️ Architecture</strong></a> •
  <a href="#-32-bit-arinc-429-word-layout"><strong>🔢 Bit Layout</strong></a> •
  <a href="#-security--vv-highlights"><strong>🛡️ V&V Matrix</strong></a> •
  <a href="#-live-demo-90-seconds"><strong>⚡ Live Demo</strong></a> •
  <a href="#-version-history"><strong>🛫 Releases</strong></a>
</p>

<br/>

<!-- Aviation HUD Banner -->
<img src="assets/hud-banner.jpg" alt="Aircraft ARINC 429 Cockpit HUD" width="100%" />

<br/><br/>

<!-- Animated Neon Divider -->
<img src="https://capsule-render.vercel.app/api?type=rect&color=0:0D1117,50:00FF66,100:0D1117&height=3" width="100%" />

</div>

> ⚠️ **SCOPE & SAFETY NOTICE:** Software-only educational verification bench. **Not** connected to aircraft hardware, **no** physical ARINC 429 electrical signaling, and **not** formally certified to DO-178C. Host-vs-wire bit-ordering assumptions are explicitly documented in [`docs/interface_specification.md`](docs/interface_specification.md).

---

## 🛰️ Architecture & Verification Flow

Every 32-bit ARINC 429 word is verified through **two independent implementations** so a bug in C cannot hide behind the same assumption in the test suite.

```text
                       ┌──────────────────────────────────────┐
                       │      32-bit ARINC 429 Test Word      │
                       └──────────────────┬───────────────────┘
                                          │
                  ┌───────────────────────┴───────────────────────┐
                  ▼                                               ▼
  ┌───────────────────────────────┐               ┌───────────────────────────────┐
  │  ⚙️ C11 Receiver Decoder      │               │  🐍 Independent Python Oracle │
  │  • Strict -Werror flags       │               │  • Reference bitfield decode  │
  │  • ASan + UBSan runtime guard │               │  • Deterministic fuzzing      │
  │  • Fail-closed error checks   │               │  • Odd-parity fault injection │
  └───────────────┬───────────────┘               └───────────────┬───────────────┘
                  │                                               │
                  └───────────────────────┬───────────────────────┘
                                          ▼
                        ┌──────────────────────────────────┐
                        │  ⚖️ Differential Comparator      │
                        │  (pytest + Exact Field Matching) │
                        └─────────────────┬────────────────┘
                                          ▼
               ┌────────────────────────────────────────────────────┐
               │  📊 Audit Evidence & CI Gate                       │
               │  • GitHub Actions CI  • reports/junit.xml          │
               │  • llvm-cov profiling • traceability_matrix.csv    │
               │  • defect_log.csv     • Tagged releases (v1.1.0)   │
               └────────────────────────────────────────────────────┘