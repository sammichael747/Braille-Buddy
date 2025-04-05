def affixDict():
    """
    Returns a dictionary mapping affix words 
    to their corresponding Braille representation
    """
    return {
    # strong groupsigns
    "ch": [[True, False], [False, False], [False, True]],
    "sh": [[True, True], [False, False], [False, True]],
    "th": [[True, True], [False, True], [False, True]],
    "wh": [[True, False], [False, True], [False, True]],
    "ou": [[True, False], [True, True], [False, True]],
    "st": [[False, True], [False, False], [True, False]],
    "gh": [[True, False], [True, False], [False, True]],
    "ed": [[True, True], [True, False], [False, True]],
    "er": [[True, True], [True, True], [False, True]],
    "ow": [[False, True], [True, False], [False, True]],
    "ar": [[False, True], [False, True], [True, False]],
    "ing": [[False, True], [False, False], [True, True]],
    # Lower groupsigns
    "ea": [[False, False], [True, False], [False, False]],
    "bb": [[False, False], [True, False], [True, False]],
    "cc": [[False, False], [True, True], [False, False]],
    "ff": [[False, False], [True, True], [True, False]],
    "gg": [[False, False], [True, True], [True, True]],
    "be": [[False, False], [True, False], [True, False]],
    "con": [[False, False], [True, True], [False, False]],
    "dis": [[False, False], [True, True], [False, True]],
    "en": [[False, False], [True, False], [False, True]],
    "in": [[False, False], [False, True], [True, False]],
    # Final letter groupsigns
    "ound": [
        [[False, True], [False, False], [False, False]],
        [[True, True], [False, False], [False, False]],
    ],
    "ance": [
        [[False, True], [False, False], [False, True]],
        [[True, False], [False, True], [False, False]],
    ],
    "sion": [
        [[False, True], [False, False], [False, True]],
        [[False, True], [False, False], [False, True]],
    ],
    "less": [
        [[False, True], [False, False], [False, True]],
        [[False, True], [True, False], [True, False]],
    ],
    "st": [
        [[False, True], [False, False], [False, True]],
        [[False, True], [True, True], [True, False]],
    ],
    "ence": [
        [[False, False], [False, True], [False, True]],
        [[True, False], [False, True], [False, False]],
    ],
    "ong": [
        [[False, False], [False, True], [False, True]],
        [[True, True], [True, True], [False, False]],
    ],
    "ful": [
        [[False, False], [False, True], [False, True]],
        [[True, False], [True, False], [True, False]],
    ],
    "tion": [
        [[False, False], [False, True], [False, True]],
        [[True, True], [False, True], [True, False]],
    ],
    "ness": [
        [[False, False], [False, True], [False, True]],
        [[False, True], [True, True], [True, False]],
    ],
    "ment": [
        [[False, False], [False, True], [False, True]],
        [[True, True], [False, True], [True, True]],
    ],
}
