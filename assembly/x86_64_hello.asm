; ============================================================
;  Hello World em assembly x86-64 (Linux, NASM)
; ------------------------------------------------------------
;  Montar e rodar:
;    nasm -f elf64 x86_64_hello.asm -o hello.o
;    ld hello.o -o hello
;    ./hello
; ============================================================

section .data
    mensagem db "Ola, hardware hacking!", 10   ; 10 = quebra de linha
    tamanho  equ $ - mensagem

section .text
    global _start

_start:
    ; write(1, mensagem, tamanho)
    mov rax, 1              ; numero da syscall write
    mov rdi, 1              ; fd 1 = stdout
    mov rsi, mensagem       ; endereco do texto
    mov rdx, tamanho        ; quantos bytes
    syscall

    ; exit(0)
    mov rax, 60             ; numero da syscall exit
    xor rdi, rdi            ; codigo de saida 0
    syscall
