import unittest
from io import StringIO
from string import ascii_letters
from unittest.mock import patch

from DSA.Ciphers.caesar_cipher import caesar_cipher, main


class TestCaesarCipher(unittest.TestCase):
    def test_shift_in_both_directions(self):
        self.assertEqual(caesar_cipher("Hello, Z!", 3), "Khoor, C!")
        self.assertEqual(caesar_cipher("Abc XYZ", -3), "Xyz UVW")

    def test_shift_limits_and_zero(self):
        self.assertEqual(caesar_cipher("Az", -25), "Ba")
        self.assertEqual(caesar_cipher("Az", 25), "Zy")
        self.assertEqual(caesar_cipher("Az", 0), "Az")

    def test_only_ascii_letters_change(self):
        text = "  Zé,\t中文 42! a "
        self.assertEqual(caesar_cipher(text, 1), "  Aé,\t中文 42! b ")
        self.assertEqual(caesar_cipher("", 3), "")

    def test_round_trip_for_every_shift(self):
        for shift in range(-25, 26):
            with self.subTest(shift=shift):
                encrypted = caesar_cipher(ascii_letters, shift)
                self.assertEqual(caesar_cipher(encrypted, -shift), ascii_letters)

    def test_invalid_shift(self):
        for shift in (-26, 26, 1.5, "3", True):
            with self.subTest(shift=shift), self.assertRaises(ValueError):
                caesar_cipher("abc", shift)

    def test_cli_preserves_spaces_and_prints_only_result(self):
        output = StringIO()
        with patch("sys.stdin", StringIO(" Zz \n+1\n")), patch("sys.stdout", output):
            main()
        self.assertEqual(output.getvalue(), " Aa \n")

    def test_cli_rejects_invalid_shift(self):
        for data in ("text\n26\n", "text\nabc\n", "text\n"):
            with self.subTest(data=data), patch("sys.stdin", StringIO(data)):
                with self.assertRaises(SystemExit):
                    main()
