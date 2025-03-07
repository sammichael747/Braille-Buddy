from grade1_braille_dict import charToMatrix

shortwords = {
    "about": [charToMatrix['a'], charToMatrix['b']],
    "above": [charToMatrix['a'], charToMatrix['b'],charToMatrix['v']],
    "according": [charToMatrix['a'], charToMatrix['c']],
    "across": [charToMatrix['a'], charToMatrix['c'], charToMatrix['r']],
    "afternoon": [charToMatrix['a'], charToMatrix['f'], charToMatrix['n']],
    "afterward": [charToMatrix['a'], charToMatrix['f'], charToMatrix['w']],
    "again": [charToMatrix['a'], charToMatrix['g']],
    "against": [charToMatrix['a'], charToMatrix['g'], charToMatrix['s'], charToMatrix['g']],
    "almost": [charToMatrix['a'], charToMatrix['l'], charToMatrix['m']],
    "already": [charToMatrix['a'], charToMatrix['l'], charToMatrix['r']],
    "also": [charToMatrix['a'], charToMatrix['l']],
    "although": [charToMatrix['a'], charToMatrix['l'], charToMatrix['t'], charToMatrix['h']],
    "altogether": [charToMatrix['a'], charToMatrix['l'], charToMatrix['t']],
    "always": [charToMatrix['a'], charToMatrix['l'], charToMatrix['w']],
    
    "because": [charToMatrix['b'], charToMatrix['e'], charToMatrix['c']],
    "before": [charToMatrix['b'], charToMatrix['e'], charToMatrix['f']],
    "behind": [charToMatrix['b'], charToMatrix['e'], charToMatrix['h']],
    "below": [charToMatrix['b'], charToMatrix['e'], charToMatrix['l']],
    "beneath": [charToMatrix['b'], charToMatrix['e'], charToMatrix['n']],
    "beside": [charToMatrix['b'], charToMatrix['e'], charToMatrix['s']],
    "between": [charToMatrix['b'], charToMatrix['e'], charToMatrix['t']],
    "beyond": [charToMatrix['b'], charToMatrix['e'], charToMatrix['y']],
    "blind": [charToMatrix['b'], charToMatrix['l']],
    "braille": [charToMatrix['b'], charToMatrix['r'], charToMatrix['l']],


    "children": [charToMatrix['c'], charToMatrix['h'], charToMatrix['n']],
    "conceive": [charToMatrix['c'], charToMatrix['n'], charToMatrix['c'], charToMatrix['v']],
    "conceiving": [charToMatrix['c'], charToMatrix['n'], charToMatrix['c'], charToMatrix['v'], charToMatrix['g']],
    "could": [charToMatrix['c'], charToMatrix['l'], charToMatrix['d']],
    
    "deceive": [charToMatrix['d'], charToMatrix['c'], charToMatrix['v']],
    "deceiving": [charToMatrix['d'], charToMatrix['c'], charToMatrix['v'], charToMatrix['v'], charToMatrix['g']],
    "declare": [charToMatrix['d'], charToMatrix['c'], charToMatrix['l']],
    "declaring": [charToMatrix['d'], charToMatrix['c'], charToMatrix['l'], charToMatrix['g']],

    "either": [charToMatrix['e'], charToMatrix['i']],
    

    "first": [charToMatrix['f'], charToMatrix['s'], charToMatrix['t']],
    "friend": [charToMatrix['f'], charToMatrix['r']],
    
    "good": [charToMatrix['g'], charToMatrix['d']],
    "great": [charToMatrix['g'], charToMatrix['r'], charToMatrix['t']],

    "herself": [charToMatrix['h'], charToMatrix['e'], charToMatrix['r'], charToMatrix['f']],
    "hm": [charToMatrix['h'], charToMatrix['m']],
    "himself": [charToMatrix['h'], charToMatrix['m'], charToMatrix['f']],
    
    "immediate": [charToMatrix['i'], charToMatrix['m'], charToMatrix['m']],
    "its": [charToMatrix['x'], charToMatrix['s']],
    "itself": [charToMatrix['x'], charToMatrix['f']],

    "letter": [charToMatrix['l'], charToMatrix['s']],
    "little": [charToMatrix['l'], charToMatrix['l']],
    
    "much": [charToMatrix['m'], charToMatrix['c'], charToMatrix['h']],
    "must": [charToMatrix['m'], charToMatrix['s'], charToMatrix['t']],
    "myself": [charToMatrix['m'], charToMatrix['y'], charToMatrix['f']],

    "necessary": [charToMatrix['n'], charToMatrix['e'], charToMatrix['c']],
    "neither": [charToMatrix['n'], charToMatrix['e'], charToMatrix['i']],

    "oneself": [charToMatrix['o'], charToMatrix['n'], charToMatrix['e'],  charToMatrix['f']],
    "ourselves": [charToMatrix['o'], charToMatrix['n'], charToMatrix['e'],  charToMatrix['f']],

    "paid": [charToMatrix['p'], charToMatrix['d']],
    "perceive": [charToMatrix['p'], charToMatrix['e'], charToMatrix['r'],  charToMatrix['c'], charToMatrix['v']],
    "perceiving": [charToMatrix['p'], charToMatrix['e'], charToMatrix['r'],  charToMatrix['c'], charToMatrix['v'], charToMatrix['g']],
    "perhaps": [charToMatrix['p'], charToMatrix['e'], charToMatrix['r'],  charToMatrix['h']],
    
    "quick": [charToMatrix['q'], charToMatrix['k']],
    "receive": [charToMatrix['r'],  charToMatrix['c'], charToMatrix['v']],
    "receiving": [charToMatrix['r'],  charToMatrix['c'], charToMatrix['v'], charToMatrix['g']],
    "rejoice": [charToMatrix['r'],  charToMatrix['j'], charToMatrix['c']],
    "rejoicing": [charToMatrix['r'],  charToMatrix['j'], charToMatrix['c'], charToMatrix['g']],

    "said": [charToMatrix['s'], charToMatrix['d']],
    "should": [charToMatrix['s'], charToMatrix['h'], charToMatrix['d']],
    "such": [charToMatrix['s'], charToMatrix['c'], charToMatrix['h']],

    "together": [charToMatrix['t'], charToMatrix['g'], charToMatrix['r']],
    "tomorrow": [charToMatrix['t'], charToMatrix['m'], charToMatrix['r']],
    "tonight": [charToMatrix['t'], charToMatrix['n'], charToMatrix['t']],
    
    "would": [charToMatrix['w'], charToMatrix['d']],
    
    "your": [charToMatrix['y'], charToMatrix['r']],
    "yourself": [charToMatrix['y'], charToMatrix['r'], charToMatrix['f']],
    "yourselves": [charToMatrix['y'], charToMatrix['r'], charToMatrix['v'], charToMatrix['s']]

}