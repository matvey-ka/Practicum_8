text = input().split()

firs_word = text[0]

for word in text:
    if word != firs_word and len(word) == len(set(word)):
        print(word)
