#!/usr/bin/env python3

import sys


def greetings_for_all(*args):

    internal_names = ["Alice", "Bob", "", "Charlie", 42]
    names = list(args) if args else internal_names

    greetings = []
    errors = []
    for name in names:
        if isinstance(name, str):
            if name is None or name == "":
                greetings.append("hello, noble stranger")
            else:
                greetings.append(f"hello, {name}")
        else:
            errors.append(f"Error! It was not a name")

    for g in greetings:
        print(g)

    for e in errors:
        print(e)

    return greetings + errors


if len(sys.argv) != 1:
    exit("Error, esse programa nao recebe argumentos pela linha de comando")
else:
    greetings_for_all()

