number = input()

print('\n' * 25)

attempts = 10

for attempt in range(attempts):

    guess = input()
    bulls = 0
    cows = 0
    result = []
    for digit in range(len(number)):
        if guess[digit] == number[digit]:
            bulls += 1
            result.append(f'[{guess[digit]}]')
        elif guess[digit] in number:
            cows += 1
            result.append(f'({guess[digit]})')
        else:
            result.append('X')
    print(''.join(result))
    print(f'Быков: {bulls}\nКоров: {cows}')

    if bulls == 4:
        print('Победа!')
else:
    print('Проигрыш')
