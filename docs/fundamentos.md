# Fundamentos de RFID/NFC — resumo de estudos

## As duas frequências que importam

| | 125 kHz (LF) | 13,56 MHz (HF/NFC) |
| --- | --- | --- |
| Exemplos | Transponder de chave antiga, tag de portaria simples | Cartão por aproximação, chave presencial, adesivo NFC |
| Memória | Quase nenhuma: só transmite o UID | Tem memória gravável (blocos/páginas) |
| Segurança | Nenhuma: quem escuta, copia | Depende da tag: de nenhuma até criptografia forte |
| Alcance | Curto | Curto (NFC é feito para encostar) |

## UID não é senha

Toda tag tem um **UID** (identificador único) que ela transmite para qualquer
leitor que chegar perto. Se um sistema libera acesso só conferindo o UID, ele
está confiando num número que qualquer um pode ler e repetir — é como aceitar
uma foto da chave em vez da chave.

Autenticação de verdade exige **desafio-resposta com criptografia**: o leitor
manda um desafio, a tag responde usando uma chave secreta que nunca sai dela.

## MIFARE Classic

- 1K de memória: 16 setores × 4 blocos × 16 bytes
- Cada setor tem **chave A** e **chave B**; de fábrica, `FF FF FF FF FF FF`
- Criptografia antiga (Crypto1), quebrada há anos: serve para estudo, não
  para proteger algo sério

## NTAG

- Memória em páginas de 4 bytes, feita para guardar **NDEF**
  (link, texto, contato)
- É a tag dos adesivos NFC e do Amiibo (NTAG215)

## Ponte com o mundo automotivo

- **Transponder da chave antiga**: primo do EM4100 de 125 kHz. O imobilizador
  lê o código e libera a partida.
- **Chave presencial**: conversa por radiofrequência com o carro; o risco
  clássico é o **relay attack** (amplificar o sinal da chave que está dentro
  de casa até o carro na rua).
- **Módulos (ECU/BCM)**: firmware em microcontrolador, memória EEPROM/flash,
  rede CAN — o próximo degrau depois de dominar tag e leitor.

## Regra do laboratório

Só testar em tag, cartão e equipamento **próprios**. Entender a falha é o
estudo; usar contra sistema dos outros é crime.
