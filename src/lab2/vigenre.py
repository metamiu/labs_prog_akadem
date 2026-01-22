def encrypt_vigenere(plaintext: str, keyword: str) -> str:
    """
    Шифрует строку шифром виженера,
    сдвиг для каждой буквы берется из ключа,
    регистр букв сохраняется.
    """
    #список сдвигов keyword (только буквы)
    shifts = []
    for kch in keyword:
        kcode = ord(kch)
        if 65 <= kcode <= 90:
            shifts.append(kcode - 65)
        elif 97 <= kcode <= 122:
            shifts.append(kcode - 97)

    if len(shifts) == 0:
        return plaintext

    ciphertext = ""
    j = 0 

    for ch in plaintext:
        code = ord(ch)

        #заглавные A-Z
        if 65 <= code <= 90:
            shift = shifts[j % len(shifts)]
            pos = code - 65
            new_pos = (pos + shift) % 26
            ciphertext += chr(65 + new_pos)
            j += 1

        #строчные a-z
        elif 97 <= code <= 122:
            shift = shifts[j % len(shifts)]
            pos = code - 97
            new_pos = (pos + shift) % 26
            ciphertext += chr(97 + new_pos)
            j += 1

        else:
            ciphertext += ch

    return ciphertext


def decrypt_vigenere(ciphertext: str, keyword: str) -> str:
    shifts = []
    for kch in keyword:
        kcode = ord(kch)
        if 65 <= kcode <= 90:
            shifts.append(kcode - 65)
        elif 97 <= kcode <= 122:
            shifts.append(kcode - 97)

    if len(shifts) == 0:
        return ciphertext

    plaintext = ""
    j = 0

    for ch in ciphertext:
        code = ord(ch)

        #заглавные A-Z
        if 65 <= code <= 90:
            shift = shifts[j % len(shifts)]
            pos = code - 65
            new_pos = (pos - shift) % 26
            plaintext += chr(65 + new_pos)
            j += 1

        #строчные a-z
        elif 97 <= code <= 122:
            shift = shifts[j % len(shifts)]
            pos = code - 97
            new_pos = (pos - shift) % 26
            plaintext += chr(97 + new_pos)
            j += 1

        else:
            plaintext += ch

    return plaintext
