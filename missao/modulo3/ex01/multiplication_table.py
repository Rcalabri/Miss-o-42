#!/usr/bin/env python3

number = float(input("Insira um numero: "))
tabuada = 0

while tabuada <= 10:
    mult = number * tabuada
    print(f"{number} * {tabuada} = {mult}")
    tabuada += 1
