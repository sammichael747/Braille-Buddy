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
    inside_number = False # Track to check if we are inside a numeric sequence
    for i, char in enumerate(word):
        if char.lower() in grd1_letter_charToMatrix():
            translated_word.append(grd1_letter_charToMatrix()[char.lower()])
        elif char in grd1_num_charToMatrix(): # For numbers, must add numeric symbol in the beginning of number sequence
            if not inside_number:
                translated_word.append(NUMERIC_SYMBOL)
                inside_number = True
            translated_word.append(grd1_num_charToMatrix()[char])
        else:
            print("Error translating: ", char)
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
    for i, word in enumerate(words):
        if word in shortwords(): # Checks if its in the shortform words dict
            message.extend(shortwords()[word])
        elif word in commonWords_ToMatrix(): # Checks if its in the common words dict
            message.extend(commonWords_ToMatrix()[word])
        else: 
            found_affix = False
            for key in affixDict(): # Checks if part of the word is in the affix dict 
                match = re.search(re.escape(key), word)
                if match:
                    # Try to match both prefix and suffix affixes
                    prefix_match = re.match(re.escape(key), word)  # Affix at the start of the word
                    suffix_match = re.search(re.escape(key) + r"$", word)  # Affix at the end of the word 
                    
                    if prefix_match:
                        found_affix = True
                        start_index = prefix_match.end()  # End of the affix (prefix)
                        before_affix = word[:start_index]
                        after_affix = word[start_index:]
                        affix = word[:start_index]  # Prefix affix
                        temp = affixDict()[affix]  # Add the prefix affix first
                        temp.extend(convert_to_grd1_braille(after_affix))  # Then convert the rest of the word
                        message.extend(temp)
                        break

                    if suffix_match:
                        found_affix = True
                        start_index = suffix_match.start()  # Start of the affix (suffix)
                        before_affix = word[:start_index]
                        after_affix = word[start_index:]
                        affix = word[start_index:]  # Suffix affix
                        temp = convert_to_grd1_braille(before_affix)  # Convert the part before the affix
                        temp.extend(affixDict()[affix])  # Add the suffix affix
                        message.extend(temp)
                        break
            if not found_affix:
                message.extend(convert_to_grd1_braille(word)) # convert each letter in the word
                
        # After processing the word, add a space unless it's the last word
        if i < len(words) - 1:
            message.append(grd1_letter_charToMatrix()[" "])
            
        message = [item for item in message if item != []]

    return message

