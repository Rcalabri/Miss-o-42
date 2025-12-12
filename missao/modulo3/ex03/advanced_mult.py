#!/usr/bin/env python3

number1 = 0

while number1 <= 10:
    print(f"Tabuada do {number1}: ", end="")
    number2 = 0 
    while number2 <= 10:
        print(number1*number2, end=" ")
        number2 += 1
    print()
    number1 += 1
