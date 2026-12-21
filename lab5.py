# don't print anything in the console, because it will take to much time
import hashlib

def crack(hash):
    for i in range(100000):
        #перетворюємо PIN у строку і додаємо необхідні нулі (напркилад, якщо i = 7, то pin = 00007
        pin = str(i).zfill(5)
        #перетворюємо pin на байтову змінну та хешуємо
        hash_obj = hashlib.md5(pin.encode())
        #перетворюємо хешований pin у шістнадцятковий ряд
        hash_value = hash_obj.hexdigest()
        #порівнюємо з вхідним значенням hash, якщо співпало - функція повертає значення pin, якщо ні - переходимо до наступної ітерації
        if hash_value == hash:
            return pin
