import sys
import math

# Auto-generated code below aims at helping you parse
# the standard input according to the problem statement.

message1 = input()
message2 = input()
message3 = input()

# Write an answer using print
# To debug: print("Debug messages...", file=sys.stderr, flush=True)

#перетворюємо вхідні hex повідомлення у байтові
m1 = bytes.fromhex(message1)
m2 = bytes.fromhex(message2)
m3 = bytes.fromhex(message3)

# оператор ^ = XOR; a - ключ Аліси; b - ключ Боба
# m1 = m ^ a
# m2 = m ^ a ^ b
# m3 = m ^ a ^ b ^ a = m ^ b ^ (a ^ a) = m ^ b ^ 0 = m ^ b
# m1 ^ m2 ^ m3 = (m ^ a) ^ (m ^ a ^ b) ^ (m ^ b) = (m ^ m ^ m) ^ (a ^ a) ^ (b ^ b) = m ^ 0 ^ 0 = m

#робимо операцію XOR для кожного байта кожно повідомлення - m1 ^ m2 ^ m3
result = []
for i in range(len(m1)):
    a = m1[i]
    b = m2[i]
    c = m3[i]

    x = a ^ b ^ c
    result.append(x)

#оскільки result - список, то перетворюємо його у байти, перетворюємо через таблицю ASCII байти у звичайний текст
result = bytes(result)
print(result.decode('ascii'))
