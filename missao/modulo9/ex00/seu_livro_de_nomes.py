#!/usr/bin/env python3

def array_of_names(people_dict):
    return [f"{first.capitalize()} {last.capitalize()}" for first, last in people_dict.items()]


pessoas = {
"jean": "valjean",
"grace": "hopper",
"xavier": "niel",
"fifi": "brindacier"
}

print(array_of_names(pessoas))

