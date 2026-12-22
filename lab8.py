import sys
import math

g, h, q = [int(i) for i in input().split()]

if h == 1:
    print(0)
else:
    #https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%93%D0%B5%D0%BB%D1%8C%D1%84%D0%BE%D0%BD%D0%B4%D0%B0_%E2%80%94_%D0%A8%D0%B5%D0%BD%D0%BA%D1%81%D0%B0
    #застосовуємо Алгоритм Гельфонда — Шенкса
    #x = i*m - j; m = isqrt(q-1) + 1; 1<=i<=m; 0<=j<m; isqrt - цілочисельний квадратний корінь; n = q - 1
    m = math.isqrt(q - 1) + 1
    #значення g^m mod q
    gamma = pow(g, m, q)

    #словник для запису значень gamma^i % q:i
    table = {}
    #запис значень gamma^i % q : i, 1<=i<=m
    value = gamma
    for i in range(1, m + 1):
        #якщо value нема у словнику, то додаємо, якщо вже таке значення є - ігноруємо (щоб зберегти найменший i)
        if value not in table:
            table[value] = i
        value = (value * gamma) % q

    value2 = h
    result = 0

    #перевірка, чи є у таблиці значення value2 = h * g^j % q
    for j in range(m):
        if value2 in table:
            x = table[value2] * m - j
            #при першому збігу записуємо значення x у відповідь, якщо x стає меншим, то тепер це значення є result
            if result == 0 or x < result:
                result = x
        value2 = (value2 * g) % q

    print(result)
