# Exercise 2 :
    # In a module called week5_exercises.py, write a function
    # concat_dico(dico1, dico2) that takes two dictionaries as parameters and
    # returns a single dictionary containing the pairs from both dictionaries. An
    # important requirement is that both dictionaries are NOT modified by the function.
        # For example:
            # >>> concat_dico ({"one":1, "two":2, "three":3},
            # {"four":4, "five":5})
            # {"one":1, "two":2, "three":3, "four":4, "five":5}
    # The Advanced bit:
        # An issue may arise when both dictionaries share a least one common key. Rewrite
        # the function so that the method stores the values in a list if dico1 and dico2 share
        # a common key. In the example below both dictionaries share the keys "two" and
        # "five".
            # >>> concat_dico ({"one":1, "two":2, "five":5},
            # {"two": "10", "five":"101"})
            # {"one":1, "two":[2, "10"], "five":[5,"101"]}

def concat_dico(dico1:dict, dico2:dict) -> dict:
    res = {}
    for key in dico1:
        res[key] = dico1[key]
    for key in dico2:
        res[key] = dico2[key]
    return res

print(concat_dico({"one": 1, "two": 2, "three": 3}, {"four": 4, "five": 5}))

# The Advanced bit:

def concat_dico_advanced(dico1:dict, dico2:dict) -> dict:
    res = {}
    for key in dico1:
        res[key] = dico1[key]
    for key in dico2:
        if (key in res) == False:
            res[key] = dico2[key]
        else:
            res[key] = [res[key], dico2[key]]
    return res

print(concat_dico_advanced({"one": 1, "two": 2, "five": 5}, {"two": "10", "five":"101"}))