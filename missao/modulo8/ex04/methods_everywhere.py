#!/usr/bin/env python3

import sys

def shrink(string):
    return string[:8]

def enlarge(string):
    s = str(string)
    if len(s) < 8:
        return s + 'z' * (8 - len(s))
    return s[:8]


if len(sys.argv) < 2:
    print("NONE")
else:
    for arg in sys.argv[1:]:
        if len(arg) > 8:
            print(shrink(arg))
        else:
            print(enlarge(arg))
