# Exercise 3:
    # In the module week5_exercises.py, write a function map_list(keys,
    # values) that takes two list of the same length as parameters and returns a
    # dictionary where the keys are the elements from the list keys and the values are
    # the elements from the list values. The mapping follows the lists indices. The
    # function returns None if the two lists do not have the same length.
        # For example:
            # >>> map_list(["un", "two"], [1,2])
            # {"un":1, "two":2}
    # The Advanced bit:
    # An issue may arise if the list keys as duplicate elements as the keys must be
    # unique. Rewrite the function so that the method returns None and print an error
    # message if keys has duplicates. Note that having duplicate values in the values
    # list is fine.
    # Note: This function could be used to map the list of English alphabet characters
    # with the list of their frequencies in the English language.

def map_list(keys:list, values:list) -> dict | None:
    if len(keys) != len(values):
        return None
    
    res = {}

    for index, key in enumerate(keys):
        res[key] = values[index]
        
    return res

print(map_list(["un", "two"], [1, 2]))

# The Advanced bit:

def has_duplicates(listArg:list) -> bool:
    seen = set()

    for x in listArg:
        if x in seen:
            return True
        seen.add(x)

    return False

def map_list_advanced(keys:list, values:list) -> dict | None:
    if len(keys) != len(values) or has_duplicates(keys) == False: 
        return None
    
    res = {}

    for index, key in enumerate(keys):
        res[key] = values[index]
        
    return res

print(map_list_advanced(["un", "two", "un"], [1, 2]))