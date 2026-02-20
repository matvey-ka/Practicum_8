text = input()

max_counter = 1
current_counter = 1

for char in range(len(text) - 1):
    if text[char] == text[char + 1]:
        current_counter += 1
        max_counter = max(max_counter, current_counter)
    else:
        current_counter = 1

print(max_counter)
