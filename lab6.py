# Good Luck!

def encode(string):
    bits = ""
    for symb in string:
        #ASCII-код символу
        ascii_code = ord(symb)
        #перетворюємо на 8-бітний двійковий рядок
        binary = format(ascii_code, '08b')
        # повторюємо кожен біт тричі
        for bit in binary:
            bits += bit * 3

    return bits


def decode(bits):
    binary = ""
    #розглядаємо по три біти
    for i in range(0, len(bits), 3):
        group = bits[i:i+3]
        #визначаємо кількість одиниць і "трійці", якщо більше за 2 - значення рівне 1
        count = 0
        if group[0] == "1":
            count+=1
        if group[1] == "1":
            count+=1
        if group[2] == "1":
            count+=1    
        if count >= 2:
            binary += '1'
        else:
            binary += '0'

    result = []

    #перетворюємо binary у восьмирозрядне (byte), а потім у десяткове (x)
    for i in range(0, len(binary), 8):
        byte = binary[i:i+8]
        x = int(byte, 2)
        result.append(x)
        
    #оскільки result - список, то перетворюємо його у байти, перетворюємо через таблицю ASCII байти у звичайний текст
    result = bytes(result)
    string = result.decode('ascii')
    return string
