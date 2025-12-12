#!/usr/bin/env python3

import sys

argumentos = len(sys.argv) - 1 
argumentos_input = sys.argv[1:]

if argumentos > 0:
    print(f"O primeiro argumento específico é: '{argumentos_input[0]}'")
else:
    print("None")