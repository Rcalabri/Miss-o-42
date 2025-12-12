#!/usr/bin/env python3

import sys

if len(sys.argv) <= 2:
    print("NONE")
else:
    arg = sys.argv[1:]
    arg.reverse()
    for a in arg:
        print(a)