"""Tests for Lab 0 Question 1"""

import sys
sys.path.append(".")

import unittest
from src.q1 import is_palindrome


class testIsPalindrome(unittest.TestCase):
    """tests for is palindrome"""""

    def test_is_palindrome_false(self) -> None:
        """returns false if not palindrome"""
        self.assertEqual(is_palindrome("car"), False)

    def test_is_palindrome_true(self) -> None:
        """returns true if palindrome"""
        self.assertEqual(is_palindrome("madam"), True)
        self.assertEqual(is_palindrome("a"), True)

    def test_is_palindrome_edgecase(self) -> None:
        """tests for edgecase palindromes"""
        self.assertEqual(is_palindrome(""), True)
        self.assertEqual(is_palindrome("13231"), True)

        



if __name__ == "__main__":
    unittest.main()
