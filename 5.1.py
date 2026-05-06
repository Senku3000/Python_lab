with open('data.txt', 'r+') as f:
    foo = f.readlines()
    print(foo)
    foo.append('123456')
    f.seek(0)
    f.writelines(foo)
    f.seek(0)
    fred = f.readlines()
    print(fred)
