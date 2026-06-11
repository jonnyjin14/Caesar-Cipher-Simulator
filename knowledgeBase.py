# knowledge Base
# key:value

import final
fruit_key = [
    "apple",
    "banana",
    "peach"
]

fruit_value = [
    "Circle and red",
    "Yellow and sweet",
    "Monkey King's favorite fruit"
]

fruit_result = dict(zip(fruit_key, fruit_value))

def encryptText():
    result = []
    for key in fruit_key:
        output = ""
        for ch in key:
            get_ch = (final.alphabet.index(ch) + final.randomNum) % len(final.alphabet)
            output += final.alphabet[get_ch]
        result.append(output)
    return result
# drink_key = [
#     "coffee",
#     "coke",
#     "tea",
#     "water"
# ]

# drink_value = [
#     "Brown and bitter",
#     "Brown but sweet",
#     "Black or green",
#     "No color"
# ]

