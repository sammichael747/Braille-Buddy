import sys
import os
import re
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from BrailleDicts.grade1_braille_dict import grd1_letter_charToMatrix, grd1_num_charToMatrix
from BrailleDicts.grade2_common_words_braille_dict import commonWords_ToMatrix
from BrailleDicts.shortformwords_braille_dict import shortwords
from BrailleDicts.affix_braille_dict import affixDict

NUMERIC_SYMBOL = [[False,True],
                [False,True],
                [True,True]]

def convert_to_grd1_braille(word: str) -> list[list[bool]]:
    """
    Convert each letter in a word into braille 
    This is known as grade 1 braille
    """
    translated_word = []
    for char in word:
        if char.lower() in grd1_letter_charToMatrix():
            translated_word.append(grd1_letter_charToMatrix()[char.lower()])
        elif char in grd1_letter_charToMatrix(): # For numbers, must add numeric symbol first 
            translated_word.append(NUMERIC_SYMBOL) 
            translated_word.append(grd1_num_charToMatrix()[char])
        else:
            print("Error translating:", char)
            translated_word.append(grd1_letter_charToMatrix()[" "])
    return translated_word

def convert_to_braille(chars: str) -> list[list[bool]]:
    """
    Convers the entire file which is passed as string using
    different conversion ways (shortwords, common words, affix 
    and grade 1 braille)
    """
    message = []
    words = chars.split(" ")  # Splits at spaces
    for word in words:
        if word in shortwords(): # Checks if its in the shortform words dict
            message.append(shortwords()[word])
        elif word in commonWords_ToMatrix(): # Checks if its in the common words dict
            message.append(commonWords_ToMatrix()[word])
        else: 
            found_affix = False
            for key in affixDict(): # Checks if part of the word is in the affix dict 
                match = re.search(re.escape(key), word)
                if match:
                    found_affix = True
                    start_index = match.start()
                    end_index = match.end()
                    before_affix = word[:start_index]
                    after_affix = word[end_index:]
                    affix = word[start_index:end_index]
                    temp = convert_to_grd1_braille(before_affix)
                    temp.append(affixDict()[affix])
                    temp.extend(convert_to_grd1_braille(after_affix))
                    message.extend(temp)
                    break
            if not found_affix:
                message.append(convert_to_grd1_braille(word)) # convert each letter in the word
               
        
        if " " in grd1_letter_charToMatrix():
            message.append(grd1_letter_charToMatrix()[" "])  # Append space matrix
        message = [item for item in message if item != []]

    return message
