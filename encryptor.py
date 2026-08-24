def rc4_init(key):
    S = list(range(256))
    j = 0
    key_bytes = key.encode('utf-8')
    for i in range(256):
        j = (j + S[i] + key_bytes[i % len(key_bytes)]) % 256
        S[i], S[j] = S[j], S[i]
    return S

def rc4_crypt(data, key):
    S = rc4_init(key)
    i = j = 0
    data = bytearray(data)
    for k in range(len(data)):
        i = (i + 1) % 256
        j = (j + S[i]) % 256
        S[i], S[j] = S[j], S[i]
        keystream_byte = S[(S[i] + S[j]) % 256]
        data[k] ^= keystream_byte
    return bytes(data)

# Read file.txt
with open("file.txt", "rb") as f:
    data = f.read()

# Encrypt
key = "SecretKey123"
encrypted_data = rc4_crypt(data, key)

# Overwrite file.txt
with open("file.txt", "wb") as f:
    f.write(encrypted_data)

print("File encrypted successfully using RC4.")