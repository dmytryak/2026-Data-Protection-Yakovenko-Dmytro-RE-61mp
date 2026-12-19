import sys
import math

# Auto-generated code below aims at helping you parse
# the standard input according to the problem statement.

message = input()

# Write an answer using print
# To debug: print("Debug messages...", file=sys.stderr, flush=True)


frequency = {
    'A': 8.08, 'B': 1.67, 'C': 3.18, 'D': 3.99,
    'E': 12.56, 'F': 2.17, 'G': 1.80, 'H': 5.27,
    'I': 7.24, 'J': 0.14, 'K': 0.63, 'L': 4.04,
    'M': 2.60, 'N': 7.38, 'O': 7.47, 'P': 1.91,
    'Q': 0.09, 'R': 6.42, 'S': 6.59, 'T': 9.15,
    'U': 2.79, 'V': 1.00, 'W': 1.89, 'X': 0.21,
    'Y': 1.65, 'Z': 0.07
}

alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


#словник усіх літер у повідомлені, заповнений 0
count = {}
for letter in alphabet:
    count[letter] = 0

#заповнюємо словник
for letter in message.upper():
    if letter in alphabet:
        count[letter] += 1

#найчастіше зустрічається літера у повідомлені
mes_max = 'A'
for letter in alphabet:
    if count[letter] > count[mes_max]:
        mes_max = letter

#найчастіше зустрічається літера у алфавіті
alp_max = 'A'
for letter in alphabet:
    if frequency[letter] > frequency[alp_max]:
        alp_max = letter
#зсув за "найпопулярнішою" літерою
shift = alphabet.index(mes_max) - alphabet.index(alp_max)

answer = ""
#розшифрування: знаходимо позицію літери, віднімаємо значення зсуву та використовуємо остачу від ділення %26
for letter in message:
    if letter.upper() in alphabet:
        index = alphabet.index(letter.upper())
        new_index = (index - shift) % 26

        decode = alphabet[new_index]

        if letter.islower():
            decode = decode.lower()

        answer += decode
    else:
        answer += letter

print(answer)
