# Software Requirements Specification (SRS)
Project: Aircraft ARINC 429 Interface Verification Test Bench (Educational Simulation)

## Scope & Limitations
- Software-only simulation in C and Python; not connected to aircraft hardware and not formally certified to DO-178C.

## Requirements

| ID | Category | Requirement Statement | Acceptance Criteria | Verification Method |
| :--- | :--- | :--- | :--- | :--- |
| REQ-001 | Decoding | Extract 8-bit Label from bits 1–8 (`raw_word & 0xFF`). | Returns exact 8-bit value; octal display matches spec. | Unit & Automated Test |
| REQ-002 | Decoding | Extract 2-bit SDI from bits 9–10 (`(raw_word >> 8) & 0x03`). | Returns value in range `0`–`3`. | Unit & Boundary Test |
| REQ-003 | Decoding | Extract 19-bit Data from bits 11–29 (`(raw_word >> 10) & 0x7FFFF`). | Returns value in range `0`–`524287`. | Unit & Boundary Test |
| REQ-004 | Decoding | Extract 2-bit SSM from bits 30–31 (`(raw_word >> 29) & 0x03`). | Returns value in range `0`–`3`. | Unit & Boundary Test |
| REQ-005 | Integrity | Evaluate odd parity across all 32 bits (bit 32 is parity bit). | `parity_valid` is `true` iff popcount(32 bits) is odd. | Positive, Negative & Fault Test |
| REQ-006 | Robustness | Handle null pointers and edge inputs without crashing. | Safe error status returned; zero undefined behavior. | Negative & Integration Test |
