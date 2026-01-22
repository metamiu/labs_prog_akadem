def encrypt_caesar(plaintext: str, shift: int = 3) -> str:
    """
    Шифрует строку шифром Цезаря,
    буквы сдвигаются на shift по алфавиту, регистр сохраняется,
    все остальные символы не меняются
    """
    ciphertext = ""
    shift = shift % 26 #сдвиг всегда будет в диапазоне от 0 до 25

    for ch in plaintext:
        code = ord(ch)

        if 65 <= code <= 90: #заглавная буква A-Z
            pos = code - 65
            new_pos = (pos + shift) % 26
            ciphertext += chr(65 + new_pos)

        elif 97 <= code <= 122: #строчная буква a-z
            pos = code - 97
            new_pos = (pos + shift) % 26
            ciphertext += chr(97 + new_pos)

        else: #другие символы не шифрует 
            ciphertext += ch

    return ciphertext


def decrypt_caesar(ciphertext: str, shift: int = 3) -> str: 
    plaintext = ""
    shift = shift % 26

    for ch in ciphertext:
        code = ord(ch)

        if 65 <= code <= 90:
            pos = code - 65
            new_pos = (pos - shift) % 26
            plaintext += chr(65 + new_pos)

        elif 97 <= code <= 122:
            pos = code - 97
            new_pos = (pos - shift) % 26
            plaintext += chr(97 + new_pos)

        else:
            plaintext += ch

    return plaintext
