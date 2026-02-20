text = input()
letters = set()

for char in text:
    if char.isalpha():
        letters.add(char)

print(len(letters))
