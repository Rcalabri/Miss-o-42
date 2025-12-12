#!/usr/bin/env python3

import sys

if len(sys.argv) == 2:
    original = sys.argv[1]
    uparg = original.lower()
    print(f"{uparg}")
else:
    print("NONE")