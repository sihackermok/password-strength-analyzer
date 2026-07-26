"""
Unit Tests for checker.py
Anugrah Community - Password Strength Analyzer
"""

import unittest
import os

from utils.checker import (
    analyze_strength,
    check_breach,
    generate_feedback,
    evaluate_password
)


class TestPasswordChecker(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        """Setup test environment (create temp breach file)."""
        cls.test_file = "test_breached.txt"

        with open(cls.test_file, "w") as f:
            f.write("123456\n")
            f.write("password\n")
            f.write("admin\n")

    @classmethod
    def tearDownClass(cls):
        """Cleanup test environment."""
        if os.path.exists(cls.test_file):
            os.remove(cls.test_file)

    # =========================
    # Strength Analysis Tests
    # =========================

    def test_weak_password(self):
        result = analyze_strength("123")
        self.assertLess(result["score"], 30)
        self.assertEqual(result["strength"], "Weak")

    def test_strong_password(self):
        result = analyze_strength("Str0ng!Pass123")
        self.assertGreaterEqual(result["score"], 60)
        self.assertIn(result["strength"], ["Strong", "Very Strong"])

    def test_empty_password(self):
        result = analyze_strength("")
        self.assertEqual(result["score"], 0)
        self.assertEqual(result["strength"], "Very Weak")

    # =========================
    # Feedback Tests
    # =========================

    def test_feedback_short_password(self):
        feedback = generate_feedback("abc")
        self.assertIn("Password terlalu pendek (minimal 8 karakter)", feedback)

    def test_feedback_missing_uppercase(self):
        feedback = generate_feedback("password123")
        self.assertIn("Tambahkan huruf kapital", feedback)

    # =========================
    # Breach Check Tests
    # =========================

    def test_breached_password(self):
        result = check_breach("123456", self.test_file)
        self.assertTrue(result)

    def test_safe_password(self):
        result = check_breach("SafePass!123", self.test_file)
        self.assertFalse(result)

    def test_missing_file(self):
        result = check_breach("password", "non_existent.txt")
        self.assertFalse(result)

    # =========================
    # Full Evaluation Test
    # =========================

    def test_full_evaluation(self):
        result = evaluate_password("123456", self.test_file)

        self.assertIn("score", result)
        self.assertIn("strength", result)
        self.assertIn("feedback", result)
        self.assertIn("breached", result)

        self.assertTrue(result["breached"])
        self.assertIsInstance(result["feedback"], list)


if __name__ == "__main__":
    unittest.main()