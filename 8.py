text = input().split()

sorted_text = sorted(text, key=len)

print(*sorted_text)
