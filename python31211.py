user_word = input("Ingresa una palabra: ")
user_word = user_word.upper()

withoutVowel = ""

for letter in user_word:
    if letter == "A":
        continue
    elif letter == "E":
        continue
    elif letter == "I":
        continue
    elif letter == "O":
        continue
    elif letter == "U":
        continue
    else:
        withoutVowel += letter

print(withoutVowel)
