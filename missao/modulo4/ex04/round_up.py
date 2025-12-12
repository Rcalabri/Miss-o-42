#!/usr/bin/env python3

number = float(input("Entre com um numero: "))
number_int = int(number)

if number == number_int:
    print(f"{number_int}")
else:
    print(f"{number_int + 1}")
