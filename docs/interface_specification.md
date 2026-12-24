# ARINC 429 Interface Specification (Software Simulation)

## 1. Scope & Limitations
- Software-only educational simulation of an ARINC 429 receiver interface.
- Not connected to physical aircraft hardware and not formally certified to DO-178C.

## 2. 32-Bit Word Layout (Software `uint32_t` Representation)
1-based bit numbering (Bit 1 = LSB `0x00000001`, Bit 32 = MSB `0x80000000`):

| Bit Range | Shift | Mask | Field | Width | Notes |
| :--- | :---: | :---: | :--- | :---: | :--- |
| Bits 1–8 | `>> 0` | `0xFF` | Label | 8 bits | Octal display; physical ARINC 429 transmits label MSB-first |
| Bits 9–10 | `>> 8` | `0x03` | SDI | 2 bits | Range `0`–`3` |
| Bits 11–29 | `>> 10` | `0x7FFFF` | Data | 19 bits | Range `0`–`524287` |
| Bits 30–31 | `>> 29` | `0x03` | SSM | 2 bits | Range `0`–`3` |
| Bit 32 | `>> 31` | `0x01` | Parity | 1 bit | Odd-parity check bit |

## 3. Odd-Parity Rule
- Total count of `1` bits across all 32 bits must be odd; an even count flags a Parity Error.

## 4. Interface Contract
- **Input:** `uint32_t raw_word`
- **Output:** Decoded struct with `label`, `sdi`, `data`, `ssm`, `parity_bit`, and `parity_valid`.
