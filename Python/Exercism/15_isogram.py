# https://exercism.org/tracks/python/exercises/isogram

def remove_all_hyphens_spaces(list):
    new_list = []
    for l in list: 
        if l == "-" or l == " ":
            continue 
        new_list.append(l)
    return new_list

def is_isogram(phrase):
    phrase = phrase.lower()
    phrase_list = list(phrase)
    if "-" in phrase_list or " " in phrase_list: 
        phrase_list = remove_all_hyphens_spaces(phrase_list)
    
    letters = set()
    for p in phrase_list: 
        if p in letters: 
            return False 
        letters.add(p)
    return True

print(is_isogram("lumberjacks"))
print(is_isogram("background"))
print(is_isogram("downstream"))
print(is_isogram("six-year-old "))
print(is_isogram("isograms"))
