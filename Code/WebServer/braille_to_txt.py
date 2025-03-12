import sys
import os
import re
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from BrailleDicts.grade1_braille_dict import grd1_charToMatrix
from BrailleDicts.grade2_common_words_braille_dict import commonWords_ToMatrix
from BrailleDicts.shortformwords_braille_dict import shortwords
from BrailleDicts.affix_braille_dict import affixDict

def convert_to_grd1_braille(word):
    translated_word = []
    for char in word:
        if char.lower() in grd1_charToMatrix():
            translated_word.append(grd1_charToMatrix()[char.lower()])
        else:
            print("Error translating:", char)
            translated_word.append(grd1_charToMatrix()[" "])
    return translated_word

def convert_to_braille(chars):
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
                    temp.append(affixDict()[key])
                    temp.extend(convert_to_grd1_braille(after_affix))
                    message.append(temp)
                    break
            if not found_affix:
                message.append(convert_to_grd1_braille(word)) # convert each letter in the word
               
        
        if " " in grd1_charToMatrix():
            message.append(grd1_charToMatrix()[" "])  # Append space matrix
        message = [item for item in message if item != []]

    return message

def main():
    test_text = " about father"
    braille_output = convert_to_braille(test_text)
    print("Braille Translation:")
    for word in braille_output:
        print(word)

# if __name__ == "__main__":
#     main()
