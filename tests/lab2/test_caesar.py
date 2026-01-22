import unittest

from src.lab2.caesar import encrypt_caesar, decrypt_caesar


class TestCaesar(unittest.TestCase):
    def test_examples_upper(self):
        self.assertEqual(encrypt_caesar("PYTHON"), "SBWKRQ")
        self.assertEqual(decrypt_caesar("SBWKRQ"), "PYTHON")

    def test_examples_lower(self):
        self.assertEqual(encrypt_caesar("python"), "sbwkrq")
        self.assertEqual(decrypt_caesar("sbwkrq"), "python")

    def test_examples_mixed_with_digits(self):
        self.assertEqual(encrypt_caesar("Python3.6"), "Sbwkrq3.6")
        self.assertEqual(decrypt_caesar("Sbwkrq3.6"), "Python3.6")

    def test_empty(self):
        self.assertEqual(encrypt_caesar(""), "")
        self.assertEqual(decrypt_caesar(""), "")

    def test_non_letters_unchanged(self):
        text = "1234!?. ,-_+=()[]{}"
        self.assertEqual(encrypt_caesar(text), text)
        self.assertEqual(decrypt_caesar(text), text)

    def test_wrap_around_upper(self):
        self.assertEqual(encrypt_caesar("XYZ", 3), "ABC")
        self.assertEqual(decrypt_caesar("ABC", 3), "XYZ")

    def test_wrap_around_lower(self):
        self.assertEqual(encrypt_caesar("xyz", 3), "abc")
        self.assertEqual(decrypt_caesar("abc", 3), "xyz")

    def test_shift_zero(self):
        text = "AbCzZ 123!"
        self.assertEqual(encrypt_caesar(text, 0), text)
        self.assertEqual(decrypt_caesar(text, 0), text)

    def test_shift_26_same_as_zero(self):
        text = "Hello, World!"
        self.assertEqual(encrypt_caesar(text, 26), text)
        self.assertEqual(decrypt_caesar(text, 26), text)

    def test_negative_shift(self):
        self.assertEqual(encrypt_caesar("ABC", -1), "ZAB")
        self.assertEqual(decrypt_caesar("ZAB", -1), "ABC")

    def test_round_trip(self):
        text = "Attack at dawn! Python3.11"
        for shift in [1, 2, 3, 7, 25, 52, -5]:
            enc = encrypt_caesar(text, shift)
            dec = decrypt_caesar(enc, shift)
            self.assertEqual(dec, text)


if __name__ == "__main__":
    unittest.main()
