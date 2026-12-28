; ============================================================
;  Piscar LED em assembly AVR (ATmega328P / Arduino Uno)
; ------------------------------------------------------------
;  Sem biblioteca, sem Arduino.h: mexendo direto nos
;  registradores da porta B. E assim que o firmware enxerga
;  o mundo — endereco de memoria que controla pino fisico.
; ============================================================

.include "m328pdef.inc"

        .org 0x0000
        rjmp main

main:
        ; configura PB5 (LED da placa, pino 13) como saida
        ldi  r16, (1 << PB5)
        out  DDRB, r16

loop:
        sbi  PORTB, PB5         ; liga o LED  (coloca 1 no pino)
        rcall atraso
        cbi  PORTB, PB5         ; desliga o LED (coloca 0 no pino)
        rcall atraso
        rjmp loop

; ------------------------------------------------------------
; atraso: loop de espera contado na mao (busy-wait)
; ------------------------------------------------------------
atraso:
        ldi  r18, 0xFF
atraso1:
        ldi  r17, 0xFF
atraso2:
        dec  r17
        brne atraso2
        dec  r18
        brne atraso1
        ret
