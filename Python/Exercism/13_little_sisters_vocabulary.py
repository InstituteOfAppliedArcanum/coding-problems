# https://exercism.org/tracks/python/exercises/little-sisters-vocab

def add_prefix_un(word):
    return "un" + word 

def make_word_groups(vocab_words):
    prefix = vocab_words[0]
    vocab_words.pop(0)
    word_groups = list()
    word_groups.append(prefix)
    for word in vocab_words: 
        new_word = prefix + word
        word_groups.append(new_word) 
    return ' :: '.join(word_groups)

def remove_suffix_ness(word):
    without_ness = word[:len(word) - 4]
    if without_ness[-1] == "i":
        without_ness_list = list(without_ness)
        without_ness_list[-1] = "y"
        without_ness = "".join(without_ness_list)
    return without_ness

def adjective_to_verb(sentence, index):
    sentence_split = sentence.split()
    word = sentence_split[index]
    if "." in word or "," in word:
        word = word[:len(word) - 1]
    return word + "en"

print(add_prefix_un("happy"))
print(add_prefix_un("manageable"))
print(make_word_groups(['en', 'close', 'joy', 'lighten']))
print(make_word_groups(['pre', 'serve', 'dispose', 'position']))
print(make_word_groups(['auto', 'didactic', 'graph', 'mate']))
print(make_word_groups(['inter', 'twine', 'connected', 'dependent']))
print(remove_suffix_ness("heaviness"))
print(remove_suffix_ness("sadness"))
print(adjective_to_verb('I need to make that bright.', -1 ))
print(adjective_to_verb('It got dark as the sun set.', 2))