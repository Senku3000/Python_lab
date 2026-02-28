name = input('enter name:')
age = int(input('enter age:'))
adrs = input('enter address:')
foo = (name, age, adrs)
for i in foo:
    print(i, end = ' ')