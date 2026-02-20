text = input()
balance = 0

for char in text:
    if char == '(':
        balance += 1
    elif char == ')':
        balance -= 1
        if balance < 0:
            break

print('Правильно' if balance == 0 else 'Неправильно')
