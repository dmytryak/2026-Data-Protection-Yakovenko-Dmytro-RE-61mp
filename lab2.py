import sys
import math

# Auto-generated code below aims at helping you parse
# the standard input according to the problem statement.

operation = input()
rotors = []
pseudo_random_number = int(input())
for i in range(3):
    rotor = input()
    rotors.append(rotor)
message = input()

# Write an answer using print
# To debug: print("Debug messages...", file=sys.stderr, flush=True)

alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

result = ""

if operation == "ENCODE":
    # шифр Цезаря
    for i in range(len(message)):
        index = alphabet.find(message[i])

        new_index = (index + pseudo_random_number + i) % 26
        result += alphabet[new_index]

    # ротори
    for rotor in rotors:
        new_result = ""
        for letter in result:
            index = alphabet.find(letter)
            new_result += rotor[index]

        result = new_result


rev_rotors = reversed(rotors)

if operation == "DECODE":

    result = message

    # ротори у зворотному порядку
    for rotor in rev_rotors:
        new_result = ""

        for letter in result:
            index = rotor.find(letter)
            new_result += alphabet[index]

        result = new_result

    # зворотний шифр Цезаря
    new_result = ""

    for i in range(len(result)):
        index = alphabet.find(result[i])
        new_index = (index - pseudo_random_number - i) % 26
        new_result += alphabet[new_index]

    result = new_result

print(result)
