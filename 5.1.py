with open('data.txt', 'w') as f:
    f.write('Hello! \n')
    f.write('1233893749279187298')
with open('data.txt', 'r') as f:
    foo = f.readline()
    print(foo)