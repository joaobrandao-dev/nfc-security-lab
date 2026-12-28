# Assembly básico — estudos

Assembly é a linguagem mais perto do hardware: cada instrução vira
praticamente uma ordem direta para o processador. Quem estuda segurança de
hardware e engenharia reversa precisa ler assembly, porque é assim que o
firmware de um módulo aparece quando você abre ele num desmontador.

## Arquivos

| Arquivo | Arquitetura | O que ensina |
| --- | --- | --- |
| `msp430_fechadura.asm` | MSP430 (16 bits) | Como uma fechadura eletrônica compara a senha — e onde mora o bug clássico |
| `avr_led.asm` | AVR (Arduino Uno) | Ligar/desligar um LED mexendo direto nos registradores da porta |
| `x86_64_hello.asm` | x86-64 (Linux) | O "hello world" no nível da syscall |

## Conceitos que aparecem aqui

- **Registradores**: as "gavetas" rápidas do processador (R0–R15 no MSP430,
  RAX/RBX/... no x86-64)
- **Instruções básicas**: `mov` (copiar), `cmp` (comparar), `jmp`/`je`/`jne`
  (desviar), `call`/`ret` (função), `add`/`sub` (aritmética)
- **Stack (pilha)**: onde a função guarda endereço de retorno e variáveis —
  e onde acontece o famoso *buffer overflow*
- **Comparação de senha**: o padrão `cmp` + desvio condicional é o coração
  de qualquer trava eletrônica, do cofre ao imobilizador

## Para praticar no navegador

- [Microcorruption](https://microcorruption.com/login) — jogo de abrir
  fechadura virtual em assembly MSP430, com depurador no navegador
