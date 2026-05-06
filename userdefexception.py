class negativenum(Exception):
    pass

def check(x):
    if x < 0:
        raise negativenum('num cant be negative')

try:
    n = int(input('enter a number:'))
    check(n)
except negativenum as e:
    print(e)
else:
    print('It was a positive number')