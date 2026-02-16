#!/usr/bin/python3

from Crypto.Cipher import AES
import base64

pt = open('plaintext.txt', 'r')
plaintext = pt.read()

ct = open('ciphertext_b64.txt', 'r')
ciphertext_b64 = ct.read()

k = open('key_b64.txt', 'r')
key_b64 = k.read()

ciphertext = base64.b64decode(ciphertext_b64.replace(" ","").replace("\n",""))
key = base64.b64decode(key_b64)

plaintext_bytes = plaintext.encode('utf-8')

p1 = plaintext_bytes[:16]
c1 = ciphertext[:16]

cipher = AES.new(key, AES.MODE_ECB)
decrypted_c1 = cipher.decrypt(c1)

IV = bytes([decrypted_c1[i] ^ p1[i] for i in range(16)])

print(IV)