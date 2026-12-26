import json
import random
import subprocess
from pathlib import Path

CLI = Path(__file__).resolve().parent.parent / "src" / "cli_decode"


def py_oracle(word: int) -> dict:
    word &= 0xFFFFFFFF
    label = word & 0xFF
    sdi = (word >> 8) & 0x03
    data = (word >> 10) & 0x7FFFF
    ssm = (word >> 29) & 0x03
    parity_bit = (word >> 31) & 0x01
    ones = word.bit_count()
    parity_valid = (ones % 2) == 1
    return {
        "raw_word": word,
        "label": label,
        "sdi": sdi,
        "data": data,
        "ssm": ssm,
        "parity_bit": parity_bit,
        "parity_valid": parity_valid,
    }


def decode_cli(arg: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [str(CLI), arg],
        capture_output=True,
        text=True,
        check=False,
    )


def test_boundary_and_walking_bits_against_oracle():
    vectors = [0x00000000, 0xFFFFFFFF, 0x55555555, 0xAAAAAAAA, 0x80000000, 0x00000001]
    vectors.extend(1 << i for i in range(32))

    for word in vectors:
        res = decode_cli(f"0x{word:08X}")
        assert res.returncode == 0, f"failed on 0x{word:08X}: {res.stderr}"
        actual = json.loads(res.stdout)
        expected = py_oracle(word)
        for k, v in expected.items():
            assert actual[k] == v, f"mismatch on {k} for 0x{word:08X}: {actual} != {expected}"


def test_seeded_fuzz_differential_and_parity_flip():
    rng = random.Random(20261226)
    for _ in range(250):
        word = rng.randrange(0, 1 << 32)
        res = decode_cli(str(word))
        assert res.returncode == 0, f"fuzz failed on {word}: {res.stderr}"
        actual = json.loads(res.stdout)
        expected = py_oracle(word)
        for k, v in expected.items():
            assert actual[k] == v

        flipped = word ^ (1 << 31)
        res_flip = decode_cli(str(flipped))
        assert res_flip.returncode == 0
        actual_flip = json.loads(res_flip.stdout)
        assert actual_flip["parity_valid"] is (not actual["parity_valid"])


def test_malformed_cli_inputs_rejected_cleanly():
    for bad in ["", "not_a_word", "0xZZZZ", "999999999999999999999999999"]:
        res = decode_cli(bad)
        assert res.returncode != 0, f"expected non-zero exit for {bad!r}"
