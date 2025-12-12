#!/usr/bin/env python3

meu_array = [2, 8, 9, 48, 8, 22, -12, 2]

novo_array = set([numero + 2 for numero in meu_array if numero > 5])

print(novo_array) 
