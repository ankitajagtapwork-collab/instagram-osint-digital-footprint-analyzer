import unittest
from unittest.mock import patch

from modules.data_validator import (
    validate_username,
    validate_number,
    validate_url,
    validate_hashtags
)
from modules.profile_analyzer import analyze_profile
from modules.post_analyzer import analyze_post
from modules.hashtag_analyzer import analyze_hashtags


class ValidatorTests(unittest.TestCase):

    def test_valid_username(self):
        self.assertTrue(validate_username("test.user_123"))

    def test_invalid_username(self):
        self.assertFalse(validate_username("invalid username!"))

    def test_valid_number(self):
        self.assertTrue(validate_number("250"))

    def test_invalid_number(self):
        self.assertFalse(validate_number("-5"))

    def test_valid_url(self):
        self.assertTrue(validate_url("https://example.com"))

    def test_hashtag_extraction(self):
        self.assertEqual(
            validate_hashtags("Hello #Python #CyberSecurity"),
            ["Python", "CyberSecurity"]
        )


class AnalyzerTests(unittest.TestCase):

    @patch("builtins.input", side_effect=[
        "testuser", "Test User", "Python developer",
        "https://example.com", "500", "100"
    ])
    def test_profile_analysis(self, mock_input):
        result = analyze_profile()
        self.assertEqual(result["username"], "testuser")
        self.assertEqual(result["followers"], 500)
        self.assertEqual(result["follower_following_ratio"], 5.0)

    @patch("builtins.input", side_effect=[
        "testuser", "Learning Python #coding #python"
    ])
    def test_post_analysis(self, mock_input):
        result = analyze_post()
        self.assertEqual(result["username"], "testuser")
        self.assertEqual(result["word_count"], 4)
        self.assertEqual(len(result["hashtags"]), 2)

    @patch("builtins.input", return_value="Learning #Python #Python #CyberSecurity")
    def test_hashtag_analysis(self, mock_input):
        result = analyze_hashtags()
        self.assertEqual(result["total_hashtags"], 3)
        self.assertEqual(result["unique_hashtags"], 2)
        self.assertEqual(result["duplicate_count"], 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)


