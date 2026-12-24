import json
import subprocess
from pathlib import Path
import pytest

CLI = str(Path(__file__).resolve().parent.parent / "src" / "cli_decode")

def run_cli(arg: str):
    return subprocess.run([CLI, arg], capture_output=True, text=True, check=False)

# TC-001 / REQ-001: Label extraction (bits 1-8)
def test_req001_label_extraction():
    res = run_cli("0x000000D5")  # label 0xD5 (octal 325)
    assert res.returncode == 0
    out = json.loads(res.stdout)
    assert out["label"] == 0xD5
    assert f"{out['label']:03o}" == "325"

# TC-002 / REQ-002: SDI extraction & boundary (bits 9-10: 0..3)
@pytest.mark.parametrize("sdi", [0, 1, 2, 3])
def test_req002_sdi_boundaries(sdi):
    word = sdi << 8
    res = run_cli(hex(word))
    assert res.returncode == 0
    assert json.loads(res.stdout)["sdi"] == sdi

# TC-003 / REQ-003: Data extraction & boundary (bits 11-29: 0..524287)
@pytest.mark.parametrize("data", [0, 1, 0x2AAAA, 0x7FFFF])
def test_req003_data_boundaries(data):
    word = data << 10
    res = run_cli(hex(word))
    assert res.returncode == 0
    assert json.loads(res.stdout)["data"] == data

# TC-004 / REQ-004: SSM extraction & boundary (bits 30-31: 0..3)
@pytest.mark.parametrize("ssm", [0, 1, 2, 3])
def test_req004_ssm_boundaries(ssm):
    word = ssm << 29
    res = run_cli(hex(word))
    assert res.returncode == 0
    assert json.loads(res.stdout)["ssm"] == ssm

# TC-005 / REQ-005: Odd parity positive (1 bit set -> odd -> valid)
def test_req005_odd_parity_valid():
    res = run_cli("0x00000001")
    assert res.returncode == 0
    out = json.loads(res.stdout)
    assert out["parity_valid"] is True

# TC-006 / REQ-005: Odd parity negative / fault injection (flip 1 bit -> even -> invalid)
def test_req005_parity_fault_injection():
    valid_word = 0x00000001
    faulty_word = valid_word ^ 0x80000000  # flip bit 32
    res = run_cli(hex(faulty_word))
    assert res.returncode == 0
    out = json.loads(res.stdout)
    assert out["parity_bit"] == 1
    assert out["parity_valid"] is False

# TC-007 / REQ-006: Invalid input handling (non-numeric & overflow)
@pytest.mark.parametrize("bad_arg", ["not_a_number", "0x100000000", "-1"])
def test_req006_invalid_inputs(bad_arg):
    res = run_cli(bad_arg)
    assert res.returncode == 3
    assert "Error" in res.stderr
