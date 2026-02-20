hint = input()
word = input()

print('\n' * 25)

mask = ['*'] * len(word)

attempts = 10

for attempt in range(attempts):

    print(hint)
    print(''.join(mask))

    choice = int(input('Буква или слово (0 - буква, 1 - слово)?'))

    if choice == 0:

        letter = input()

        for char in range(len(word)):
            if word[char].lower() == letter.lower():
                mask[char] = word[char]

        if '*' not in mask:
            print(''.join(mask))
            print('Победа!')
            break
    else:

        guess = input()

        if guess.lower() == word.lower():
            print('Победа!')
            break
        else:
            print('Проигрыш!')
            break
else:
    print('Проигрыш!')
