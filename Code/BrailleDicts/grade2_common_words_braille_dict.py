def commonWords_ToMatrix() :
    return {
    # Strong Contractions
    "and" : [
            [True,True],
            [True,False],
            [True,True]
        ],
    "for" : [
            [True,True],
            [True,True],
            [True,True]
        ],
    "of" : [
            [True,False],
            [True,True],
            [True,True]
        ],
    "the" : [
            [False,True],
            [True,False],
            [True,True]
        ],
    "with" : [
            [False,True],
            [True,True],
            [True,True]
        ],
    # Strong Wordsigns
    "child" : [
            [True,False],
            [False,False],
            [False,True]
        ],
    "shall" : [
            [True,True],
            [False,False],
            [False,True]
        ],
    "this" : [
            [True,True],
            [False,True],
            [False,True]
        ],
    "which" : [
            [True,False],
            [False,True],
            [False,True]
        ],
    "out" : [
            [True,False],
            [True,True],
            [False,True]
        ],
    "still" : [
            [False,True],
            [False,False],
            [True,False]
        ],
    # Lower Wordsigns
    "be" : [
            [False,False],
            [True,False],
            [True,False]
        ],
    "enough" : [
            [False,False],
            [True,False],
            [False,True]
        ],
    "were" : [
            [False,False],
            [True,True],
            [True,True]
        ],
    "his" : [
            [False,False],
            [True,False],
            [True,True]
        ],
    "in" : [
            [False,False],
            [False,True],
            [True,False]
        ],
    "was" : [
            [False,False],
            [False,True],
            [True,True]
        ],
    # Initial-Letter Contractions
    'day': [
            [[False,False],
            [False,True],
            [False,False]],
            [[True,True],
            [False,True],
            [False,False]]
        ],
    'ever': [
            [[False,False],
            [False,True],
            [False,False]],
            [[True,False],
            [False,True],
            [False,False]]
        ],
    'father': [
            [[False,False],
            [False,True],
            [False,False]],
            [[True,True],
            [True,False],
            [False,False]]
        ],
    'here': [
            [[False,False],
            [False,True],
            [False,False]],
            [[True,False],
            [True,True],
            [False,False]]
        ],
    'here': [
            [[False,False],
            [False,True],
            [False,False]],
            [[True,False],
            [True,True],
            [False,False]]
        ],
    'know': [
            [[False,False],
            [False,True],
            [False,False]],
            [[False,False],
            [True,False],
            [False,False]]
        ],
    'lord': [
            [[False,False],
            [False,True],
            [False,False]],
            [[True,False],
            [True,False],
            [True,False]]
        ],
    'mother': [
            [[False,False],
            [False,True],
            [False,False]],
            [[True,True],
            [False,False],
            [True,False]]
        ],
    'name': [
            [[False,False],
            [False,True],
            [False,False]],
            [[True,True],
            [False,True],
            [True,False]]
        ],
    'name': [
            [[False,False],
            [False,True],
            [False,False]],
            [[True,True],
            [False,True],
            [True,False]]
        ],
    'one': [
            [[False,False],
            [False,True],
            [False,False]],
            [[True,False],
            [False,True],
            [True,False]]
        ],
    'part': [
            [[False,False],
            [False,True],
            [False,False]],
            [[True,True],
            [True,False],
            [True,False]]
        ],
    'question': [
            [[False,False],
            [False,True],
            [False,False]],
            [[True,True],
            [True,True],
            [True,False]]
        ],
    'right': [
            [[False,False],
            [False,True],
            [False,False]],
            [[True,False],
            [True,True],
            [True,False]]
        ],
    'some': [
            [[False,False],
            [False,True],
            [False,False]],
            [[False,True],
            [True,False],
            [True,False]]
        ],
    'time': [
            [[False,False],
            [False,True],
            [False,False]],
            [[False,True],
            [True,True],
            [True,False]]
        ],
    'under': [
            [[False,False],
            [False,True],
            [False,False]],
            [[True,False],
            [False,False],
            [True,False]]
        ],
    'work': [
            [[False,False],
            [False,True],
            [False,False]],
            [[False,True],
            [True,True],
            [False,True]]
        ],
    'young': [
            [[False,False],
            [False,True],
            [False,False]],
            [[True,True],
            [False,True],
            [True,True]]
        ],
    'there': [
            [[False,False],
            [False,True],
            [False,False]],
            [[False,True],
            [True,False],
            [True,True]]
        ],
    'character': [
            [[False,False],
            [False,True],
            [False,False]],
            [[True,False],
            [False,False],
            [False,True]]
        ],
    'through': [
            [[False,False],
            [False,True],
            [False,False]],
            [[True,True],
            [False,True],
            [False,True]]
        ],
    'where': [
            [[False,False],
            [False,True],
            [False,False]],
            [[True,False],
            [False,True],
            [False,True]]
        ],
    'ought': [
            [[False,False],
            [False,True],
            [False,False]],
            [[True,False],
            [True,True],
            [False,True]]
        ],
    'upon': [
            [[False,True],
            [False,True],
            [False,False]],
            [[True,False],
            [False,False],
            [True,True]]
        ],
    'word': [
            [[False,True],
            [False,True],
            [False,False]],
            [[False,True],
            [True,True],
            [False,True]]
        ],
    'these': [
            [[False,True],
            [False,True],
            [False,False]],
            [[False,True],
            [True,True],
            [False,True]]
        ],
    'those': [
            [[False,True],
            [False,True],
            [False,False]],
            [[True,True],
            [False,True],
            [False,True]]
        ],
    'whose': [
            [[False,True],
            [False,True],
            [False,False]],
            [[True,False],
            [False,True],
            [False,True]]
        ],
    'cannot': [
            [[True,False],
            [True,False],
            [True,False]],
            [[True,True],
            [False,False],
            [False,False]]
        ],
    'had': [
            [[True,False],
            [True,False],
            [True,False]],
            [[True,False],
            [True,True],
            [False,False]]
        ],
    'many': [
            [[True,False],
            [True,False],
            [True,False]],
            [[True,True],
            [False,False],
            [True,False]]
        ],
    'spirit': [
            [[True,False],
            [True,False],
            [True,False]],
            [[False,True],
            [True,False],
            [True,False]]
        ],
    'world': [
            [[True,False],
            [True,False],
            [True,False]],
            [[False,True],
            [True,True],
            [False,True]]
        ],
    'their': [
            [[True,False],
            [True,False],
            [True,False]],
            [[False,True],
            [True,False],
            [True,True]]
        ]
}
   