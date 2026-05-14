def vigenere_decrypt(ciphertext, key):
    decrypted = []
    key = key.upper()
    key_indices = [ord(k) - ord('A') for k in key]
    for i, char in enumerate(ciphertext.upper()):
        if char.isalpha():
            shift = key_indices[i % len(key)]
            decrypted_char = chr((ord(char) - ord('A') - shift + 26) % 26 + ord('A'))
            decrypted.append(decrypted_char)
        else:
            decrypted.append(char)
    return ''.join(decrypted)

