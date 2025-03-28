
def grd1_num_charToMatrix():
    return {
    """
    '0': [
            [False,True],
            [True,True],
            [False,False]
        ],
    '1': [
            [True,False],
            [False,False],
            [False,False]
        ],
    '2': [
            [True,False],
            [True,False],
            [False,False]
        ],
    '3': [
            [True,True],
            [False,False],
            [False,False]
        ],
    '4': [
            [True,True],
            [False,True],
            [False,False]
        ],
    '5': [
            [True,False],
            [False,True],
            [False,False]
        ],
    '6': [
            [True,True],
            [True,False],
            [False,False]
        ],
    '7': [
            [True,True],
            [True,True],
            [False,False]
        ],
    '8': [
            [True,False],
            [True,True],
            [False,False]
        ],
    '9': [
            [False,True],
            [True,False],
            [False,False]
        ]
    """
    '0': [
            [True,False],
            [False,True],
            [True,True]
        ],
    '1': [
            [True,False],
            [True,False],
            [False,False]
        ],
    '2': [
            [True,False],
            [True,False],
            [False,False]
        ],
    '3': [
            [True,True],
            [False,False],
            [False,False]
        ],
    '4': [
            [True,True],
            [False,True],
            [False,False]
        ],
    '5': [
            [True,False],
            [False,True],
            [False,False]
        ],
    '6': [
            [True,False],
            [False,True],
            [True,True]
        ],
    '7': [
            [True,False],
            [False,True],
            [True,True]
        ],
    '8': [
            [True,False],
            [False,True],
            [True,True]
        ],
    '9': [
            [True,False],
            [False,True],
            [True,True]
        ]
    }

def grd1_letter_charToMatrix():
    return {
    " " : [[False,False],[False,False],[False,False]],
    "a" : [
            [True,False],
            [False,False],
            [False,False]
        ],
    "b" : [
            [True,False],
            [True,False],
            [False,False]
        ],
    "c" : [
            [True,True],
            [False,False],
            [False,False]
        ],
    "d" : [
            [True,True],
            [False,True],
            [False,False]
        ],
    "e" : [
            [True,False],
            [False,True],
            [False,False]
        ],
    "f" : [
            [True,True],
            [True,False],
            [False,False]
        ],
    "g" : [
            [True,True],
            [True,True],
            [False,False]
        ],
    "h" : [
            [True,False],
            [True,True],
            [False,False]
        ],
    "i" : [
            [False,True],
            [True,False],
            [False,False]
        ],
    "j" : [
            [False,True],
            [True,True],
            [False,False]
        ],
    "k" : [
            [True,False],
            [False,False],
            [True,False]
        ],
    "l" : [
            [True,False],
            [True,False],
            [True,False]
        ],
    "m" : [
            [True,True],
            [False,False],
            [True,False]
        ],
    "n" : [
            [True,True],
            [False,True],
            [True,False]
        ],
    "o" : [
            [True,False],
            [False,True],
            [True,False]
        ],
    "p" : [
            [True,True],
            [True,False],
            [True,False]
        ],
    "q" : [
            [True,True],
            [True,True],
            [True,False]
        ],
    "r" : [
            [True,False],
            [True,True],
            [True,False]
        ],
    "s" : [
            [False,True],
            [True,False],
            [True,False]
        ],
    "t" : [
            [False,True],
            [True,True],
            [True,False]
        ],
    "u" : [
            [True,False],
            [False,False],
            [True,True]
        ],
    "v" : [
            [True,False],
            [True,False],
            [True,True]
        ],
    "w" : [
            [False,True],
            [True,True],
            [False,True]
        ],
    "x" : [
            [True,True],
            [False,False],
            [True,True]
        ],
    "y" : [
            [True,True],
            [False,True],
            [True,True]
        ],
    "z" : [
            [True,False],
            [False,True],
            [True,True]
        ],
    "'": [
            [False,False],
            [False,False],
            [True,False]
        ],
    ':': [
            [False,False],
            [True,True],
            [False,False]
        ],
    '_': [
            [[False,False],
            [False,False],
            [False,True]],
            [[False,False],
            [False,False],
            [True,True]]
        ],
    '__': [
            [[False,False],
            [False,True],
            [False,False]],
            [[False,False],
            [False,False],
            [False,True]],
            [[False,False],
            [False,False],
            [True,True]]
        ],
    ';': [
            [False,False],
            [True,False],
            [True,False]
        ],
    '?': [
            [False,False],
            [True,False],
            [True,True]
        ],
    '!' : [
            [False,False],
            [True,True],
            [True,False]
        ],
    # '...' : [
    #         [False,False],
    #         [True,True],
    #         [True,False]
    #     ],
    '/' : [
            [[False,True],
            [False,True],
            [False,True]],
            [[False,True],
            [False,False],
            [True,False]]
        ],
    "\\" : [
            [[False,True],
            [False,True],
            [False,True]],
            [[True,False],
            [False,False],
            [False,True]]
        ],
    '"': [
            [False,False],
            [True,False],
            [True,True]
        ],
    ',': [
            [False,False],
            [True,False],
            [False,False]
        ],
    '-': [
            [False,False],
            [False,False],
            [True,True]
        ],
    '.': [
            [False,False],
            [True,True],
            [False,True]
        ],
    # Grouping punctuation
    '(': [
            [[False,False],
            [False,True],
            [False,False]],
            [[True,False],
            [True,False],
            [False,True]]
        ],
    ')': [
            [[False,False],
            [False,True],
            [False,False]],
            [[False,True],
            [False,True],
            [True,False]]
        ],
    '[': [
            [[False,True],
            [False,False],
            [False,True]],
            [[True,False],
            [True,False],
            [False,True]]
        ],
    ']': [
            [[False,True],
            [False,False],
            [False,True]],
            [[False,True],
            [False,True],
            [True,False]]
        ],
    '{': [
            [[False,True],
            [False,True],
            [False,True]],
            [[True,False],
            [True,False],
            [False,True]]
        ],
    '}': [
            [[False,True],
            [False,True],
            [False,True]],
            [[False,True],
            [False,True],
            [True,False]]
        ],
    '<': [
            [[False,True],
            [False,False],
            [False,False]],
            [[True,False],
            [True,False],
            [False,True]]
        ],
    '<': [
            [[False,True],
            [False,False],
            [False,False]],
            [[False,True],
            [False,True],
            [True,False]]
        ],
    '=': [
            [[False,False],
            [False,True],
            [False,False]],
            [[False,False],
            [True,True],
            [True,True]]
        ],
    '$': [
            [[False,True],
            [False,False],
            [False,False]],
            [[False,True],
            [True,False],
            [True,False]]
        ],
    # Special Symbols
    '%': [
            [[False,True],
            [False,False],
            [False,True]],
            [[False,False],
            [False,True],
            [True,True]]
        ],
        """
    '#': [
            [[False,True],
            [False,True],
            [False,True]],
            [[True,True],
            [False,True],
            [False,True]]
        ],
        """
    '#': [ 
            [False,True],
            [False,True],
            [True,True]
         ],
    '&': [
            [[False,True],
            [False,False],
            [False,False]],
            [[True,True],
            [True,False],
            [True,True]]
        ],
    '@': [
            [[False,True],
            [False,False],
            [False,False]],
            [[True,False],
            [False,False],
            [False,False]]
        ],
    '*': [
            [[False,False],
            [False,True],
            [False,False]],
            [[False,False],
            [False,True],
            [True,False]]
        ],
}


