# ARINC 429 Interface Specification (Software Simulation)

## 1. Scope & Limitations
- Software-only educational simulation of an ARINC 429 receiver interface.
- Not connected to physical aircraft hardware, no electrical bus signaling, and not formally certified to DO-178C.
- Intended to demonstrate deterministic decoding, independent verification, and traceable testing practices.

## 2. 32-Bit Word Layout (`uint32_t` Host Representation)
1-based bit numbering (`Bit 1 = LSB 0x00000001`, `Bit 32 = MSB 0x80000000`):

| Bit Range | C Shift | Mask | Field | Width | Notes |
| --- | --- | --- | --- | --- | --- |
| Bits 1–8 | `>> 0` | `0xFF` | Label | 8 bits | Octal display; physical ARINC 429 transmits label MSB-first on the wire |
| Bits 9–10 | `>> 8` | `0x03` | SDI | 2 bits | Source/Destination Identifier (`0–3`) |
| Bits 11–29 | `>> 10` | `0x7FFFF` | Data | 19 bits | Raw unsigned integer (`0–524287`); BNR/BCD scaling out of scope for v1.1 |
| Bits 30–31 | `>> 29` | `0x03` | SSM | 2 bits | Sign/Status Matrix (`0–3`); passed through without semantic override |
| Bit 32 | `>> 31` | `0x01` | Parity | 1 bit | Odd-parity check bit |

### Bit-Ordering & Assumptions
- **Wire vs. Host Order:** This decoder operates on a pre-assembled 32-bit `uint32_t` host word. It does **not** perform physical wire bit-reversal on the 8-bit Label field.
- **Data Interpretation:** The 19-bit `data` field is extracted as an unsigned raw value (`uint32_t`) to avoid undefined sign-extension bugs during shifts.
- **Reserved/Fault States:** Reserved SSM values are preserved verbatim in the output struct so downstream systems (not the raw decoder) apply application-level validity rules.

## 3. Odd-Parity Rule
- Total count of `1` bits across all 32 bits must be **odd**; an even count sets `parity_valid = false` (fail-closed flag, no silent coercion).

## 4. Interface Contract
- **Input:** `uint32_t raw_word`
- **Output:** Decoded struct containing `label`, `sdi`, `data`, `ssm`, `parity_bit`, and `parity_valid`.