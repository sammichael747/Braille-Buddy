from .grade1_braille_dict import grd1_letter_charToMatrix

def shortwords() : 
    """
    Returns a dictionary mapping shortwords 
    to their corresponding Braille representation
    """
    grd1_dict = grd1_letter_charToMatrix()
    return {
    "about": [grd1_dict['a'], grd1_dict['b']],
    "above": [grd1_dict['a'], grd1_dict['b'],grd1_dict['v']],
    "according": [grd1_dict['a'], grd1_dict['c']],
    "across": [grd1_dict['a'], grd1_dict['c'], grd1_dict['r']],
    "afternoon": [grd1_dict['a'], grd1_dict['f'], grd1_dict['n']],
    "afterward": [grd1_dict['a'], grd1_dict['f'], grd1_dict['w']],
    "again": [grd1_dict['a'], grd1_dict['g']],
    "against": [grd1_dict['a'], grd1_dict['g'], grd1_dict['s'], grd1_dict['g']],
    "almost": [grd1_dict['a'], grd1_dict['l'], grd1_dict['m']],
    "already": [grd1_dict['a'], grd1_dict['l'], grd1_dict['r']],
    "also": [grd1_dict['a'], grd1_dict['l']],
    "although": [grd1_dict['a'], grd1_dict['l'], grd1_dict['t'], grd1_dict['h']],
    "altogether": [grd1_dict['a'], grd1_dict['l'], grd1_dict['t']],
    "always": [grd1_dict['a'], grd1_dict['l'], grd1_dict['w']],
    
    "because": [grd1_dict['b'], grd1_dict['e'], grd1_dict['c']],
    "before": [grd1_dict['b'], grd1_dict['e'], grd1_dict['f']],
    "behind": [grd1_dict['b'], grd1_dict['e'], grd1_dict['h']],
    "below": [grd1_dict['b'], grd1_dict['e'], grd1_dict['l']],
    "beneath": [grd1_dict['b'], grd1_dict['e'], grd1_dict['n']],
    "beside": [grd1_dict['b'], grd1_dict['e'], grd1_dict['s']],
    "between": [grd1_dict['b'], grd1_dict['e'], grd1_dict['t']],
    "beyond": [grd1_dict['b'], grd1_dict['e'], grd1_dict['y']],
    "blind": [grd1_dict['b'], grd1_dict['l']],
    "braille": [grd1_dict['b'], grd1_dict['r'], grd1_dict['l']],


    "children": [grd1_dict['c'], grd1_dict['h'], grd1_dict['n']],
    "conceive": [grd1_dict['c'], grd1_dict['n'], grd1_dict['c'], grd1_dict['v']],
    "conceiving": [grd1_dict['c'], grd1_dict['n'], grd1_dict['c'], grd1_dict['v'], grd1_dict['g']],
    "could": [grd1_dict['c'], grd1_dict['l'], grd1_dict['d']],
    
    "deceive": [grd1_dict['d'], grd1_dict['c'], grd1_dict['v']],
    "deceiving": [grd1_dict['d'], grd1_dict['c'], grd1_dict['v'], grd1_dict['v'], grd1_dict['g']],
    "declare": [grd1_dict['d'], grd1_dict['c'], grd1_dict['l']],
    "declaring": [grd1_dict['d'], grd1_dict['c'], grd1_dict['l'], grd1_dict['g']],

    "either": [grd1_dict['e'], grd1_dict['i']],
    

    "first": [grd1_dict['f'], grd1_dict['s'], grd1_dict['t']],
    "friend": [grd1_dict['f'], grd1_dict['r']],
    
    "good": [grd1_dict['g'], grd1_dict['d']],
    "great": [grd1_dict['g'], grd1_dict['r'], grd1_dict['t']],

    "herself": [grd1_dict['h'], grd1_dict['e'], grd1_dict['r'], grd1_dict['f']],
    "hm": [grd1_dict['h'], grd1_dict['m']],
    "himself": [grd1_dict['h'], grd1_dict['m'], grd1_dict['f']],
    
    "immediate": [grd1_dict['i'], grd1_dict['m'], grd1_dict['m']],
    "its": [grd1_dict['x'], grd1_dict['s']],
    "itself": [grd1_dict['x'], grd1_dict['f']],

    "letter": [grd1_dict['l'], grd1_dict['s']],
    "little": [grd1_dict['l'], grd1_dict['l']],
    
    "much": [grd1_dict['m'], grd1_dict['c'], grd1_dict['h']],
    "must": [grd1_dict['m'], grd1_dict['s'], grd1_dict['t']],
    "myself": [grd1_dict['m'], grd1_dict['y'], grd1_dict['f']],

    "necessary": [grd1_dict['n'], grd1_dict['e'], grd1_dict['c']],
    "neither": [grd1_dict['n'], grd1_dict['e'], grd1_dict['i']],

    "oneself": [grd1_dict['o'], grd1_dict['n'], grd1_dict['e'],  grd1_dict['f']],
    "ourselves": [grd1_dict['o'], grd1_dict['n'], grd1_dict['e'],  grd1_dict['f']],

    "paid": [grd1_dict['p'], grd1_dict['d']],
    "perceive": [grd1_dict['p'], grd1_dict['e'], grd1_dict['r'],  grd1_dict['c'], grd1_dict['v']],
    "perceiving": [grd1_dict['p'], grd1_dict['e'], grd1_dict['r'],  grd1_dict['c'], grd1_dict['v'], grd1_dict['g']],
    "perhaps": [grd1_dict['p'], grd1_dict['e'], grd1_dict['r'],  grd1_dict['h']],
    
    "quick": [grd1_dict['q'], grd1_dict['k']],
    "receive": [grd1_dict['r'],  grd1_dict['c'], grd1_dict['v']],
    "receiving": [grd1_dict['r'],  grd1_dict['c'], grd1_dict['v'], grd1_dict['g']],
    "rejoice": [grd1_dict['r'],  grd1_dict['j'], grd1_dict['c']],
    "rejoicing": [grd1_dict['r'],  grd1_dict['j'], grd1_dict['c'], grd1_dict['g']],

    "said": [grd1_dict['s'], grd1_dict['d']],
    "should": [grd1_dict['s'], grd1_dict['h'], grd1_dict['d']],
    "such": [grd1_dict['s'], grd1_dict['c'], grd1_dict['h']],

    "together": [grd1_dict['t'], grd1_dict['g'], grd1_dict['r']],
    "tomorrow": [grd1_dict['t'], grd1_dict['m'], grd1_dict['r']],
    "tonight": [grd1_dict['t'], grd1_dict['n'], grd1_dict['t']],
    
    "would": [grd1_dict['w'], grd1_dict['d']],
    
    "your": [grd1_dict['y'], grd1_dict['r']],
    "yourself": [grd1_dict['y'], grd1_dict['r'], grd1_dict['f']],
    "yourselves": [grd1_dict['y'], grd1_dict['r'], grd1_dict['v'], grd1_dict['s']]

}