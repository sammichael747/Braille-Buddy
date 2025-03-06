import sys
import os
import re
sys.path.append(os.path.abspath(".."))  # Moves up to parent_folder
from braille_dicts.grade1_braille_dict import grd1_charToMatrix
from braille_dicts.grade2_common_words_braille_dict import commonWords_ToMatrix
from braille_dicts.shortformwords_braille_dict import shortwords
from braille_dicts.affix_braille_dict import affixDict

def convert_to_grd1_braille(word):
    translated_word = []
    for char in word:
        if char.lower() in grd1_charToMatrix:
            translated_word.append(grd1_charToMatrix[char.lower()])
        else:
            print("Error translating:", char)
            translated_word.append(grd1_charToMatrix[" "])
    return translated_word

def convert_to_braille(chars):
    message = []
    word = ""
    for i in range(len(chars)):
        char = chars[i]
        if char == " ":
            if word in shortwords: 
                message.append([shortwords[word]])
            elif word in commonWords_ToMatrix:
                message.append([commonWords_ToMatrix[word]])
            else:
                found_affix = False
                for key in affixDict:
                    match = re.search(re.escape(key), word)
                    if match:
                        found_affix = True
                        start_index = match.start()
                        end_index = match.end()
                        before_affix = word[:start_index]
                        after_affix = word[end_index:]
                        affix = word[start_index:end_index]
                        temp = convert_to_grd1_braille(before_affix)
                        temp.append(affixDict[key])
                        temp.extend(convert_to_grd1_braille(after_affix))
                        message.append([temp])
                        break
                if not found_affix:
                    message.append([convert_to_grd1_braille(word)])
            word = ""
        else:
            word += char
    if word: # Append last word in the document (in the case the last word isn't followed by a " " char)
        message.append([convert_to_grd1_braille(word)])
    return message

def main():
    test_text = "hello world"
    braille_output = convert_to_braille(test_text)
    print("Braille Translation:")
    for word in braille_output:
        print(word)

if __name__ == "__main__":
    main()
