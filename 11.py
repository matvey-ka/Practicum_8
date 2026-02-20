cities = input().split()

winner = ''

for step in range(len(cities) - 1):
    if cities[step][-1].lower() != cities[step + 1][0].lower():
        if (step + 1) % 2 == 0:
            winner = 'Vasya is winner!'
        else:
            winner = 'Petya is winner!'
        break

else:
    if len(cities) % 2 == 0:
        winner = 'Vasya is winner!'
    else:
        winner = 'Petya is winner!'

print(winner)
