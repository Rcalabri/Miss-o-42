#!/usr/bin/env python3


saida = "STOP"
entrada = input("Ola, Digite STOP para encerrar o programa ou digite alguma coisa: ")

if entrada != saida:
    while True:
        entrada = input("Eu entendi! Mais alguma coisa? ")
        if entrada == saida:
            break