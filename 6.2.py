class DUPLICTAE(Exception): pass
class NOT_FOUND(Exception): pass

p = {}

def getdata(n):
    for _ in range(n):
        c = input()
        try:
            if c in p:
                raise DUPLICTAE
            p[c] = {'n': input(), 'q': int(input()), 'pr': float(input())}
        except DUPLICTAE:
            print('Product details already present')

def SEARCH(c):
    try:
        if c not in p:
            raise NOT_FOUND
        print(p[c]['q'] * p[c]['pr'])
    except NOT_FOUND:
        print('NOT_FOUND')

getdata(2)
SEARCH(input())