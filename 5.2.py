with open('fruit.txt', 'w') as f:
    l = []
    for i in range(5):
        temp = input('enter fruit:')
        l.append(temp + '\n')
    f.writelines(l)
with open('fruit.txt', 'r') as f:
    foo = f.read()
    print(foo)