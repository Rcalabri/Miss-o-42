#!/usr/bin/env python3

import sys

if len(sys.argv) != 2:
    print("None")
else:
    arg1 = "z"
    arg2 = sys.argv[1]
    
    contagem = arg2.count(arg1)
    if contagem == 0:
        print("NONE")
    else:
        print(arg1 * contagem)