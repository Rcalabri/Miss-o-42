#!/usr/bin/env python3

number = int(input("insira um numero ate 25: "))

if number > 25:
        print("erro, insira um valor ate 25")
else:
    while number <= 25:
        print(f"o numero e {number} ")
        number += 1
