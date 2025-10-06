# Exercise 4:
    # In the module week5_exercises.py, implement reverse_dictionary(dico)
    # a function that reverse the mapping between keys and values. The parameter
    # dico is a dictionary where the keys and values are all immutable. The function
    # should return a dictionary where the pair key1:value1 in dico becomes the pair
    # value1:key1. For example
        # >>> reverse_dictionary({"one":1, "two":2})
        # {1:"one", 2:"two"}
    # The Advanced bit:
    # An issue may arise again if the dictionary dico has duplicate elements in its
    # values. Rewrite the function so that the method returns None and prints an error
    # message if that is the case.

def reverse_dictionary(dico:dict) -> dict:
    res = {}

    for key in dico:
        res[dico[key]] = key

    return res

print(reverse_dictionary({"one": 1, "two": 2}))

# The Advanced bit:

def has_duplicates(listArg:list) -> bool:
    seen = set()

    for x in listArg:
        if x in seen:
            return True
        seen.add(x)

    return False

def reverse_dictionary_advanced(dico:dict) -> dict | None:
    res = {}

    if has_duplicates(list(dico.values())):
        return None

    for key in dico:
        res[dico[key]] = key

    return res

print(reverse_dictionary_advanced({"one": 1, "two": 2, "three": 2}))