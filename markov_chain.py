import time
import random
print("I am a markov chain generator")
current_word = input("What word would you like to start with?     ")
current_word= current_word.lower()
print(current_word, end=" ", flush=True)
cups = {"one": ["fish", "has"],
        "two": ["fish"],
        "red": ["fish"],
        "blue": ["fish"],
        "this": ["one"],
        "has": ["a"],
        "a": ["little"],
        "little": ["car"],
        "car": ["one"],
        "fish": ["two", "red", "blue", "this"]}
next_word_options = []
next_word=current_word
for i in range(100):
    next_word_options = cups[next_word]
    next_word = random.choice(next_word_options)
    time.sleep(0.1)
    print(next_word, end=" ", flush=True)
