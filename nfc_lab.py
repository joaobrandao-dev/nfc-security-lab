#!/usr/bin/env python3
"""
NFC Security Lab — simulador educacional de leitor RFID/NFC.

Inspirado no fluxo de comandos do Proxmark3, mas 100% simulado:
nenhuma tag real é lida ou escrita. O objetivo é aprender os conceitos
(UID, frequência, estrutura de memória) antes de ir para o hardware.

Uso:
    python nfc_lab.py
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Tag:
    """Uma tag virtual colocada sobre a mesa do laboratório."""

    name: str
    uid: str
    frequency: str  # "HF" (13.56 MHz) ou "LF" (125 kHz)
    technology: str
    blocks: dict[int, str] = field(default_factory=dict)
    info: str = ""


TAGS: list[Tag] = [
    Tag(
        name="MIFARE Classic 1K",
        uid="04 A3 7F 2B",
        frequency="HF",
        technology="ISO14443-A / 13.56 MHz",
        blocks={
            0: "04 A3 7F 2B 91 08 04 00 62 63 64 65 66 67 68 69",
            4: "43 48 45 46 45 20 4E 46 43 20 4C 41 42 21 00 00",
        },
        info=(
            "MIFARE Classic 1K: 16 setores x 4 blocos = 64 blocos de 16 bytes.\n"
            "Cada setor tem chave A e chave B. De fabrica: FF FF FF FF FF FF"
        ),
    ),
    Tag(
        name="NTAG215",
        uid="04 5C 19 E2 7A 61 80",
        frequency="HF",
        technology="ISO14443-A / 13.56 MHz",
        blocks={
            0: "04 5C 19 E2 7A 61 80 48 00 00 00 00 E1 10 3E 00",
            4: "03 2A D1 01 26 55 04 67 69 74 68 75 62 2E 63 6F",
        },
        info=(
            "NTAG215: memoria em paginas de 4 bytes, guarda NDEF (link, texto...).\n"
            "E a tag dos adesivos NFC e do Amiibo."
        ),
    ),
    Tag(
        name="EM4100",
        uid="0F 00 8A 3C 91",
        frequency="LF",
        technology="LF RFID / 125 kHz",
        blocks={0: "(tag LF nao tem blocos: ela so transmite o UID sem parar)"},
        info=(
            "EM4100: tag de 125 kHz, sem senha e sem memoria util.\n"
            "Mesma ideia do transponder de chave automotiva antiga: so o UID."
        ),
    ),
]


class NfcLab:
    """Estado do laboratório: qual tag está na mesa e missões cumpridas."""

    def __init__(self) -> None:
        self.tag_index = 0
        self.missions: set[str] = set()

    @property
    def tag(self) -> Tag:
        return TAGS[self.tag_index]

    # -- comandos ---------------------------------------------------------
    def run(self, raw: str) -> str:
        cmd = raw.strip().lower()
        if not cmd:
            return ""
        if cmd == "help":
            return self._help()
        if cmd in ("trocar tag", "swap"):
            return self._swap()
        if cmd == "hf search":
            return self._search("HF")
        if cmd == "lf search":
            return self._search("LF")
        if cmd == "hf mf info":
            return self._info()
        if cmd.startswith("hf mf rdbl"):
            return self._read_block(cmd)
        return "[-] Comando nao reconhecido. Digita help."

    def _help(self) -> str:
        return (
            "Comandos:\n"
            "  hf search            procura tag de 13.56 MHz (NFC)\n"
            "  lf search            procura tag de 125 kHz (chave antiga)\n"
            "  hf mf info           info da tag atual\n"
            "  hf mf rdbl --blk N   le o bloco N da memoria\n"
            "  trocar tag           coloca outra tag virtual na mesa\n"
            "  sair                 encerra o laboratorio"
        )

    def _swap(self) -> str:
        self.tag_index = (self.tag_index + 1) % len(TAGS)
        self.missions.clear()
        return "[+] Voce colocou outra tag na mesa. Ninguem sabe o que ela e... ainda."

    def _search(self, frequency: str) -> str:
        tag = self.tag
        if tag.frequency != frequency:
            hint = "lf search" if frequency == "HF" else "hf search"
            return f"[-] Nenhuma tag {frequency} encontrada. Dica: tenta {hint}..."
        self.missions.update({"tipo", "uid"})
        return (
            "[+] Tag encontrada!\n"
            f"    Tipo: {tag.technology}\n"
            f"    UID:  {tag.uid}\n"
            f"    Nome provavel: {tag.name}"
        )

    def _info(self) -> str:
        if "tipo" not in self.missions:
            return "[-] Primeiro descobre o que ela e com hf search ou lf search."
        return f"[+] {self.tag.info}"

    def _read_block(self, cmd: str) -> str:
        parts = cmd.replace("--blk", " ").split()
        try:
            number = int(parts[-1])
        except (ValueError, IndexError):
            return "[-] Uso: hf mf rdbl --blk N"
        data = self.tag.blocks.get(number)
        if data is None:
            return f"[-] Bloco {number} vazio ou protegido por chave. Tenta o bloco 0 ou o 4."
        self.missions.add("bloco")
        extra = ""
        if number == 4 and self.tag.name.startswith("MIFARE"):
            extra = '\n    Em texto: "CHEFE NFC LAB!"'
        return f"[+] Bloco {number}:\n    {data}{extra}"

    def score(self) -> str:
        done = len(self.missions)
        suffix = " — zerou! Troca a tag pra outra rodada." if done == 3 else ""
        return f"🏆 Missoes: {done}/3{suffix}"


def main() -> None:
    lab = NfcLab()
    print("📡 NFC Security Lab — Proxmark de mentirinha ligado.")
    print("Uma tag misteriosa esta na mesa. Digita help pra comecar.\n")
    while True:
        try:
            raw = input("pm3 --> ")
        except (EOFError, KeyboardInterrupt):
            print("\nAte mais!")
            break
        if raw.strip().lower() in ("sair", "exit", "quit"):
            print("Ate mais!")
            break
        output = lab.run(raw)
        if output:
            print(output)
            print(lab.score())
            print()


if __name__ == "__main__":
    main()
