"""Testes do simulador NFC Security Lab."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from nfc_lab import NfcLab  # noqa: E402


def test_hf_search_finds_mifare():
    lab = NfcLab()
    output = lab.run("hf search")
    assert "MIFARE Classic" in output
    assert "UID" in output


def test_lf_search_misses_hf_tag():
    lab = NfcLab()
    assert "Nenhuma tag LF" in lab.run("lf search")


def test_read_block_4_decodes_message():
    lab = NfcLab()
    lab.run("hf search")
    assert "CHEFE NFC LAB" in lab.run("hf mf rdbl --blk 4")


def test_swap_cycles_to_lf_tag():
    lab = NfcLab()
    lab.run("trocar tag")  # NTAG215
    lab.run("trocar tag")  # EM4100
    assert "EM4100" in lab.run("lf search")


def test_unknown_command():
    assert "nao reconhecido" in NfcLab().run("abracadabra")
