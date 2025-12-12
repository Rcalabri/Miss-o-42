#!/usr/bin/env python3

numero = float(input("Digite um numero: "))

if(numero == round(numero)):
    print(f"{int(numero)} é um numero inteiro!")
else:
    print(f"{numero} é um numero decimal!")