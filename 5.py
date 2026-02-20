string_1 = set(input())
string_2 = set(input())
string_3 = set(input())

only_1 = string_1 - string_2 - string_3
only_2 = string_2 - string_1 - string_3
only_3 = string_3 - string_1 - string_2

result = only_1 | only_2 | only_3

print(result)
