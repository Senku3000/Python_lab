with open('newfile.txt', 'w') as f:
    l = ['abc', 'abcde', 'asdfkjlad', 'a', 'gg']
    f.writelines(f"{i}\n" for i in l)
with open('newfile.txt', 'r') as f:
    foo = f.readlines()
    for i in foo:
        if len(i) > 3:
            print(i, end = '')