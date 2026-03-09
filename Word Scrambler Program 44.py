import random

word = input("Enter a word: ")

letters = list(word)
random.shuffle(letters)

scrambled = "".join(letters)

print("Scrambled word:", scrambled)