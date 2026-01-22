import unittest

from src.lab2.rsa import is_prime, gcd, multiplicative_inverse, generate_keypair, encrypt, decrypt


class TestRSA(unittest.TestCase):
    def test_is_prime_basic(self):
        self.assertFalse(is_prime(-10))
        self.assertFalse(is_prime(0))
        self.assertFalse(is_prime(1))

        self.assertTrue(is_prime(2))
        self.assertTrue(is_prime(3))
        self.assertTrue(is_prime(5))
        self.assertTrue(is_prime(11))

        self.assertFalse(is_prime(4))
        self.assertFalse(is_prime(8))
        self.assertFalse(is_prime(9))
        self.assertFalse(is_prime(12))

    def test_gcd_basic(self):
        self.assertEqual(gcd(12, 15), 3)
        self.assertEqual(gcd(3, 7), 1)
        self.assertEqual(gcd(0, 5), 5)
        self.assertEqual(gcd(5, 0), 5)

    def test_gcd_negative(self):
        self.assertEqual(gcd(-12, 15), 3)
        self.assertEqual(gcd(12, -15), 3)
        self.assertEqual(gcd(-12, -15), 3)

    def test_multiplicative_inverse_example(self):
        self.assertEqual(multiplicative_inverse(7, 40), 23)

    def test_multiplicative_inverse_property(self):
        pairs = [(3, 10), (7, 40), (17, 3120), (11, 60)]
        for e, phi in pairs:
            d = multiplicative_inverse(e, phi)
            self.assertEqual((d * e) % phi, 1)

    def test_generate_keypair_errors(self):
        with self.assertRaises(ValueError):
            generate_keypair(4, 11)  
        with self.assertRaises(ValueError):
            generate_keypair(11, 11) 

    def test_generate_keypair_structure_and_properties(self):
        p = 17
        q = 23
        public, private = generate_keypair(p, q)

        e, n1 = public
        d, n2 = private

        self.assertEqual(n1, p * q)
        self.assertEqual(n2, p * q)

        phi = (p - 1) * (q - 1)

        self.assertEqual(gcd(e, phi), 1)
        self.assertEqual((d * e) % phi, 1)

    def test_encrypt_decrypt_round_trip(self):
        p = 17
        q = 23
        public, private = generate_keypair(p, q)

        text = "Hello!"
        cipher = encrypt(public, text)
        plain = decrypt(private, cipher)
        self.assertEqual(plain, text)


if __name__ == "__main__":
    unittest.main()
