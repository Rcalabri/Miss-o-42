#!/usr/bin/env python3

def find_the_redheads(family_dict):
    return [name for name, hair in family_dict.items() if hair == "red"]

família_dupont = {
"florian": "red",
"marie": "blond",
"virginie": "brunette",
"david": "red",
"franck": "red"
}

print(find_the_redheads(família_dupont))

