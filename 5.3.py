with open('hobbies.txt', 'w') as f:
    l = []
    for i in range(5):
        temp = input('enter hobbies:')
        l.append(temp + '\n')
    f.writelines(l)
with open('hobbies.txt', 'r') as f:
    foo = f.read()
    print(foo)