import unittest

from src.lab2.vigenre import encrypt_vigenere, decrypt_vigenere


class TestVigenere(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(encrypt_vigenere("PYTHON", "A"), "PYTHON")
        self.assertEqual(encrypt_vigenere("python", "a"), "python")
        self.assertEqual(encrypt_vigenere("ATTACKATDAWN", "LEMON"), "LXFOPVEFRNHR")

        self.assertEqual(decrypt_vigenere("PYTHON", "A"), "PYTHON")
        self.assertEqual(decrypt_vigenere("python", "a"), "python")
        self.assertEqual(decrypt_vigenere("LXFOPVEFRNHR", "LEMON"), "ATTACKATDAWN")

    def test_empty_text(self):
        self.assertEqual(encrypt_vigenere("", "LEMON"), "")
        self.assertEqual(decrypt_vigenere("", "LEMON"), "")

    def test_key_without_letters(self):
        text = "Hello, World!"
        self.assertEqual(encrypt_vigenere(text, "123!"), text)
        self.assertEqual(decrypt_vigenere(text, "123!"), text)

    def test_non_letters_not_encrypted_and_key_not_advanced(self):
        self.assertEqual(encrypt_vigenere("A-A", "BC"), "B-C")
        self.assertEqual(decrypt_vigenere("B-C", "BC"), "A-A")

    def test_case_preserved(self):
        self.assertEqual(encrypt_vigenere("AbZ", "B"), "BcA")
        self.assertEqual(decrypt_vigenere("BcA", "B"), "AbZ")

    def test_round_trip(self):
        text = "Attack at dawn! Python3.11"
        keys = ["A", "b", "LEMON", "Key", "abc", "Z"]
        for key in keys:
            enc = encrypt_vigenere(text, key)
            dec = decrypt_vigenere(enc, key)
            self.assertEqual(dec, text)


if __name__ == "__main__":
    unittest.main()
