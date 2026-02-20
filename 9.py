text = input().split()

for word in text:
    if text.count(word) == 2:
        print(word)
        break
