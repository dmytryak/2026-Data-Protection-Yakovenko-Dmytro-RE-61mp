#використовується бібліотека cryptography - pip install cryptography
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes #Cipher - об'єкт, який задає алгоритм, ключ та режим шифрування, algorithms - алгоритм шифрування (AES), modes - режим роботи (CTR)

#ключ AES-256
key = bytes([
    0x9f, 0xbd, 0xe6, 0x4f, 0xad, 0xe1, 0xf3, 0x9d,
    0x5e, 0x53, 0x7f, 0xbb, 0x92, 0x96, 0x85, 0x10,
    0x9f, 0xbd, 0xe6, 0x4f, 0xad, 0xe1, 0xf3, 0x9d,
    0x5e, 0x53, 0x7f, 0xbb, 0x92, 0x96, 0x85, 0x10
])

#початкове значення лічильника
nonce = bytes([
    0xd7, 0xc9, 0xc5, 0xaf, 0x7f, 0xd1, 0xe8, 0x9e,
    0x83, 0xbe, 0x8c, 0xa9, 0xac, 0x7e, 0xd0, 0x00
])

#початкове повідомлення та його перетворення у байти
text = "Ваша задача: написати реалізацію AES в іншому режимі шифрування, розмістити на GitHub і вислати сюди посилання на свій репозиторій. Має бути реалізація зашифрування і розшифрування."
byte_text = text.encode()

#об'єкт AES у режимі CTR
cipher = Cipher(
    algorithms.AES(key),
    modes.CTR(nonce),
)
#об'єкт для шифрування
encryptor = cipher.encryptor()
#шифрування
encrypted_data = encryptor.update(byte_text) + encryptor.finalize() #update() - передає дані на шифрування та повертає результат обробки; finalize() - завершує операцію шифрування та повертає можливі залишкові дані (у CTR завжди порожній результат, бо немає буферизації)
print("Зашифровані дані (HEX):")
print(encrypted_data.hex())



#об'єкт для розшифрування
decryptor = cipher.decryptor()
#розшифрування
decrypted_data = decryptor.update(encrypted_data) + decryptor.finalize()

print()
print("Розшифровані дані:")
print(decrypted_data.decode())
