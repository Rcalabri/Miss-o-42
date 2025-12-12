#!/usr/bin/env python3

import sys

if len(sys.argv) > 1:
    initial_param = sys.argv[1]
    user_input = input("What was the parameter? ")
    
    if user_input == initial_param:
        print("Good Job!")
    else:
        print("Nop, sorry...")
else:
    print("NONE")
