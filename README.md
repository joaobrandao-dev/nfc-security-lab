# NFC Security Lab 📡

Laboratório de estudos em **segurança de hardware**, com foco em **RFID/NFC** e sistemas embarcados — a mesma tecnologia por trás de cartão por aproximação, tag de acesso, chave presencial e imobilizador automotivo.

> Projeto educacional. Todos os experimentos aqui usam **tags virtuais simuladas** ou devem ser feitos apenas em dispositivos próprios, em ambiente de laboratório.

## Por que este projeto?

Trabalho com suporte de TI e diagnóstico automotivo e estudo Análise e Desenvolvimento de Sistemas. Este repositório é onde junto as duas pontas: **programação + eletrônica embarcada**, estudando como sistemas de identificação por radiofrequência funcionam — e como eles podem falhar.

## O que tem aqui

| Arquivo | O que faz |
| --- | --- |
| `nfc_lab.py` | Simulador de leitor NFC/RFID em **Python**, estilo Proxmark3: você digita comandos e interage com tags virtuais |
| `assembly/` | Estudos de **Assembly**: fechadura em MSP430, LED em AVR, hello world x86-64 |
| `embedded/leitor_pn532_esp32.ino` | Leitor NFC real em **C++** (ESP32 + PN532) — próximo passo da bancada |
| `docs/fundamentos.md` | Resumo de estudos: 125 kHz vs 13,56 MHz, UID, MIFARE, NTAG, imobilizador |
| `tests/test_nfc_lab.py` | Testes automatizados do simulador |

**Linguagens do projeto:** Python · C/C++ (embarcado) · Assembly (MSP430, AVR, x86-64)

## Como rodar

Requer apenas Python 3.10+ (sem dependências externas).

```bash
python nfc_lab.py
```

Dentro do simulador, comece com:

```text
pm3 --> help
pm3 --> hf search
pm3 --> hf mf info
pm3 --> hf mf rdbl --blk 4
```

Se a tag misteriosa não responder em `hf search`, pense: e se ela for de **125 kHz**, como o transponder de uma chave antiga?

```text
pm3 --> lf search
```

## Conceitos praticados

- Diferença entre RFID de baixa frequência (125 kHz) e NFC (13,56 MHz)
- UID: o "número de série" que toda tag grita para o leitor
- Estrutura de memória do MIFARE Classic (setores, blocos, chaves A/B)
- NTAG e NDEF (a tag dos adesivos NFC)
- Por que tag que só mostra UID **não é** autenticação de verdade
- Ponte com o mundo automotivo: transponder, imobilizador e chave presencial

## Roadmap

- [x] Simulador de comandos estilo Proxmark3 com tags virtuais
- [ ] Leitura de tag real com PN532 + ESP32
- [ ] Dump e análise de MIFARE Classic próprio
- [ ] Estudo de relay attack em chave presencial (teoria + defesa)
- [ ] Comunicação com rede CAN em bancada

## Autor

**João Luiz Fermino Brandão** — estudante de ADS na USCS, suporte de TI e diagnóstico automotivo.
GitHub: [@joaobrandao-dev](https://github.com/joaobrandao-dev)
