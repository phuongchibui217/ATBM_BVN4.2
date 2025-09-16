def mahoathaythe(text: str, k: int = 20) -> str:
    ketqua = []
    for ch in text:
        if 'A' <= ch <= 'Z':
            ketqua.append(chr((ord(ch) - ord('A') + k) % 26 + ord('A')))
        elif 'a' <= ch <= 'z':
            ketqua.append(chr((ord(ch) - ord('a') + k) % 26 + ord('a')))
        else:
            ketqua.append(ch)  
    return ''.join(ketqua)

plaintext = "P=BuiPhuongChi"
k = 20

ciphertext = mahoathaythe(plaintext, k)
print("Plaintext: ", plaintext)
print("k =", k)
print("Ciphertext:", ciphertext)

