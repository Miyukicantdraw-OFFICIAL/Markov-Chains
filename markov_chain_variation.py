import time
import random
print("I am a markov chain generator")
current_word = input("What word would you like to start with?     ")
current_word= current_word.lower()
print(current_word, end=" ", flush=True)
cups = {'i': ['am', 'am', 'do', 'do', 'do', 'would', 'would', 'do', 'do', 'do', 'do', 'do', 'do', 'do', 'do', 'would', 'would', 'would', 'do'], 
        'am': ['sam', 'that'], 
        'sam': ['sam', 'i'], 
        'that': ['sam-i-am', 'sam-i-am', 'sam-i-am'],
        'sam-i-am': ['that', 'i', 'do', 'i', 'would', 'would'], 
        'do': ['not', 'you', 'not', 'not', 'not', 'not', 'not', 'not', 'not', 'not', 'not', 'not', 'not'],
        'not': ['like', 'like', 'like', 'like', 'like', 'like', 'like', 'like', 'like', 'like', 'like', 'like', 'like', 'in', 'with', 'in', 'with', 'eat', 'eat', 'eat', 'like'],
        'like': ['that', 'green', 'them', 'green', 'them', 'them', 'them', 'green', 'them', 'them', 'them', 'them', 'them', 'them', 'them', 'green', 'them', 'them'],
        'you': ['like', 'like', 'like', 'like', 'eat', 'eat'],
        'green': ['eggs', 'eggs', 'eggs', 'eggs', 'eggs'],
        'eggs': ['and', 'and', 'and', 'and', 'and'],
        'and': ['ham', 'ham', 'ham', 'ham', 'ham'],
        'ham': ['i', 'would', 'i', 'i', 'i'],
        'them': ['sam-i-am', 'here', 'here', 'anywhere', 'sam-i-am', 'in', 'with', 'in', 'with', 'here', 'anywhere', 'sam-i-am', 'in', 'with', 'here', 'anywhere', 'sam-i-am'],
        'would': ['you', 'not', 'not', 'you', 'you', 'you', 'you', 'not', 'not', 'not'],
        'here': ['or', 'or', 'or', 'or'],
        'or': ['there', 'there', 'there', 'there'],
        'there': ['i', 'i', 'i', 'i'],
        'anywhere': ['i', 'i', 'i'],
        'in': ['a', 'a', 'a', 'a', 'a'],
        'a': ['house', 'mouse', 'house', 'mouse', 'box', 'fox', 'box', 'fox', 'house', 'mouse'],
        'house': ['would', 'i', 'not'],
        'with': ['a', 'a', 'a', 'a', 'a'],
        'mouse': ['i', 'i', 'i'],
        'eat': ['them', 'them', 'them', 'them', 'green'],
        'box': ['would', 'not'], 'fox': ['not', 'not']}
next_word_options = []
next_word=current_word
if current_word in cups:
    for i in range(10000):
        next_word_options = cups[next_word]
        next_word = random.choice(next_word_options)
        time.sleep(0.1)
        print(next_word, end=" ", flush=True)
else:
    print("\nSorry, you can't use this as a starting word :(")
