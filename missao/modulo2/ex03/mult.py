#!/usr/bin/env python3

number1 = float(input("Digite um numero: "))
number2 = float(input("Digite outro numero: "))

mult = number1 * number2

if mult > 0:
    print(f"Seu resultado {mult} e possitivo")
elif mult < 0:
    print(f"seu resultado {mult} e negativo")
else:
    print(f"seu resutado {mult} e zero, possitivo e negativo")