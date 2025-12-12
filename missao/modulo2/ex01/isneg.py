#!/usr/bin/env python3

number = float(input("Digite um numero: "))

if number < 0:
    print(f"Seu numero {number} e negativo")
elif number > 0:
    print(f"Seu numero {number} e possitivo")
else: 
    print(f"Este número {number} é positivo e negativo")