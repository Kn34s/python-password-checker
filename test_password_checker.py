import unittest
import password_checker as pc

class TestPasswordChecker(unittest.TestCase):

    def test_length(self):
        self.assertTrue(pc.check_length("abcabcabcabc"))
        self.assertFalse(pc.check_length("abc"))
        
    def test_upper_lower(self):
        self.assertTrue(pc.check_upperkeys("ABC"))
        self.assertFalse(pc.check_upperkeys("abc"))

        self.assertTrue(pc.check_lowerkeys("abc"))
        self.assertFalse(pc.check_lowerkeys("ABC"))

    def test_number(self):
        self.assertTrue(pc.check_numberkeys("123"))
        self.assertFalse(pc.check_numberkeys("abc"))

    def test_special(self):
        self.assertTrue(pc.check_specialkeys("?*_!"))
        self.assertFalse(pc.check_specialkeys("abc"))

    def test_turkish_uppercase(self):
        self.assertTrue(pc.check_upperkeys("İŞĞÜ"))

    def test_length_boundary(self):
        self.assertFalse(pc.check_length("a" * 11))
        self.assertTrue(pc.check_length("a" * 12))
        self.assertTrue(pc.check_length("a" * 13))

    def test_score(self):
        cases = [
            ("abc", 0, 1),
            ("Abcdefghij1!", 0, 5),
            ("aaaBBB123!!!", 3, 2),
            ("aaaaaa", 1, 0),
            ("aaabbb", 2, 0),
        ]
        for sample, groups, expected in cases:
            with self.subTest(sample=sample):
                _, repeats, score = pc.analyze(sample)
                self.assertEqual(repeats, groups)
                self.assertEqual(score, expected)


if __name__ == "__main__":
    unittest.main()
