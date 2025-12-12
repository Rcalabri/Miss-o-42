#!/usr/bin/env python3

import sys
'''
frase_completa = " ".join(sys.argv[1:])

if frase_completa:
        upfrase = frase_completa.upper()
        print(f"{upfrase}")
else:
        print("none")

'''

if len(sys.argv) == 2:
    original = sys.argv[1]
    uparg = original.upper()
    print(f"{uparg}")
else:
    print("NONE")