; ============================================================
;  Fechadura eletronica em assembly MSP430 (estudo educacional)
; ------------------------------------------------------------
;  Mostra o padrao classico de comparacao de senha que aparece
;  em firmware de trava eletronica — e o bug de comparacao
;  byte a byte que vaza a senha pelo tempo de resposta
;  (timing attack). Codigo de estudo, nao roda em hardware real
;  sem adaptacao de linker/registradores do modelo exato.
; ============================================================

        .text
        .global main
        .global verifica_senha

; ------------------------------------------------------------
; verifica_senha
;   Entrada: R12 = endereco do buffer digitado pelo usuario
;            R13 = tamanho digitado
;   Saida:   R12 = 1 se a senha confere, 0 se nao confere
; ------------------------------------------------------------
verifica_senha:
        cmp     #4, R13         ; senha tem 4 digitos?
        jne     senha_errada    ; tamanho errado -> nega de cara

        mov     #senha_correta, R14   ; R14 aponta para a senha guardada
        clr     R15                   ; R15 = indice i = 0

loop_compara:
        cmp     #4, R15
        jeq     senha_certa     ; comparou os 4 bytes -> libera

        mov.b   @R12, R11       ; R11 = byte digitado[i]
        cmp.b   @R14, R11       ; compara com senha_correta[i]
        jne     senha_errada    ; <-- BUG DE ESTUDO: sai no 1o erro.
                                ; Quem mede o tempo descobre quantos
                                ; digitos acertou. Correcao: comparar
                                ; todos os bytes e so decidir no fim.

        inc     R12             ; avanca nos dois buffers
        inc     R14
        inc     R15             ; i++
        jmp     loop_compara

senha_certa:
        mov     #1, R12
        ret

senha_errada:
        clr     R12
        ret

; ------------------------------------------------------------
main:
        mov     #buffer_usuario, R12
        mov     #4, R13
        call    #verifica_senha
        cmp     #1, R12
        jeq     abre_porta
        jmp     nega_acesso

abre_porta:
        ; aqui o firmware acionaria o rele da fechadura
        jmp     fim

nega_acesso:
        ; aqui o firmware apitaria e contaria a tentativa
        jmp     fim

fim:
        jmp     fim             ; loop infinito (padrao em embarcado)

; ------------------------------------------------------------
        .data
senha_correta:  .byte 0x31, 0x32, 0x33, 0x34   ; "1234" (exemplo!)
buffer_usuario: .byte 0x31, 0x32, 0x33, 0x34
