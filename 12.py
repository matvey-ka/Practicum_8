import keyword

name = input()
if name.isidentifier() and not keyword.iskeyword(name):
    print('It is a name!')
else:
    print('It is not a name!')
