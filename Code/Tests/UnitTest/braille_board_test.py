import unittest
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from WebServer.braille_to_txt import convert_to_braille, convert_to_grd1_braille
from BrailleDicts.grade1_braille_dict import grd1_letter_charToMatrix, grd1_num_charToMatrix
from BrailleDicts.grade2_common_words_braille_dict import commonWords_ToMatrix
from BrailleDicts.affix_braille_dict import affixDict
from BrailleDicts.shortformwords_braille_dict import shortwords


class TestBrailleConversion(unittest.TestCase):
    
    def test_single_letter(self):
        """Test conversion of letter 'a' to Braille matrix of convert_to_braille function """
        expected_matrix = grd1_letter_charToMatrix()['a']
        try:
            self.assertEqual(convert_to_braille("a"), [expected_matrix])
        except AssertionError as e:
            print(f"Test Failed: test_single_letter\nExpected: {[expected_matrix]}\nGot: {convert_to_braille('a')}")
            raise e

    def test_single_letter_grd1_braille(self):
        """Test conversion of letter 't' to Braille matrix of convert_to_grd1_braille """
        expected_matrix = grd1_letter_charToMatrix()['t']
        try:
            self.assertEqual(convert_to_grd1_braille("t"), [expected_matrix])
        except AssertionError as e:
            print(f"Test Failed: test_single_letter_t\nExpected: {[expected_matrix]}\nGot: {convert_to_grd1_braille('t')}")
            raise e

    def test_single_number(self):
        """Test conversion of number '1' to ensure numeric symbol is added """
        expected_matrix = [[[False, True], [False, True], [True, True]]]  # Numeric symbol
        expected_matrix.append(grd1_num_charToMatrix()['1'])
        try:
            self.assertEqual(convert_to_grd1_braille("1"), expected_matrix)
        except AssertionError as e:
            print(f"Test Failed: test_single_number\nExpected: {expected_matrix}\nGot: {convert_to_grd1_braille('1')}")
            raise e

    def test_simple_word_conversion(self):
        """Test conversion of simple word 'sat' """
        expected_matrix = [
            grd1_letter_charToMatrix()['s'],
            grd1_letter_charToMatrix()['a'],
            grd1_letter_charToMatrix()['t']
        ]
        try:
            self.assertEqual(convert_to_braille("sat"), expected_matrix)
        except AssertionError as e:
            print(f"Test Failed: test_simple_word_conversion\nExpected: {expected_matrix}\nGot: {convert_to_braille('sat')}")
            raise e

    def test_common_word_conversion(self):
        """Test conversion of common word 'name' """
        expected_matrix = commonWords_ToMatrix()['name']
        try:
            self.assertEqual(convert_to_braille("name"), [expected_matrix])
        except AssertionError as e:
            print(f"Test Failed: test_common_word_conversion\nExpected: {[expected_matrix]}\nGot: {convert_to_braille('name')}")
            raise e

    def test_affix_word_conversion(self):
        """Test conversion of affix words 'round' """
        expected_matrix = [grd1_letter_charToMatrix()['r']]
        expected_matrix.extend(affixDict()['ound'])  # 'ound' is an affix 
        try:
            self.assertEqual(convert_to_braille("round"), expected_matrix)
        except AssertionError as e:
            print(f"Test Failed: test_affix_word_conversion\nExpected: {expected_matrix}\nGot: {convert_to_braille('round')}")
            raise e

    def test_shortform_word_conversion(self):
        """Test conversion of shortform words 'about' """
        expected_matrix = shortwords()['about']
        try:
            self.assertEqual(convert_to_braille("about"), [expected_matrix])
        except AssertionError as e:
            print(f"Test Failed: test_shortform_word_conversion\nExpected: {[expected_matrix]}\nGot: {convert_to_braille('about')}")
            raise e

    def test_sentence_conversion(self):
        """Test conversion of sentence including spaces 'hi bye' """
        expected_matrix = [
            grd1_letter_charToMatrix()['h'],
            grd1_letter_charToMatrix()['i'],
            grd1_letter_charToMatrix()[" "],  # Space
            grd1_letter_charToMatrix()['b'],
            grd1_letter_charToMatrix()['y'],
            grd1_letter_charToMatrix()['e']
        ]
        try:
            self.assertEqual(convert_to_braille("hi bye"), expected_matrix)
        except AssertionError as e:
            print(f"Test Failed: test_sentence_conversion\nExpected: {expected_matrix}\nGot: {convert_to_braille('hi bye')}")
            raise e

    def test_unknown_character(self):
        """Test conversion of unknown character ~"""
        expected_matrix = [grd1_letter_charToMatrix()[" "]]  # Should map to space matrix
        try:
            self.assertEqual(convert_to_grd1_braille("~"), expected_matrix)
        except AssertionError as e:
            print(f"Test Failed: test_unknown_character\nExpected: {expected_matrix}\nGot: {convert_to_grd1_braille('~')}")
            raise e

if __name__ == "__main__":
    unittest.main()
