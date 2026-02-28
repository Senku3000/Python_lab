import random as r
u = ['r', 'p', 's']

while True:
    rps = input('enter choice (r/p/s):')
    idx = r.randint(0,2)
    comp = u[idx]
    if comp == 'r':
        if rps == 'r':
            print('draw')
        elif rps == 'p':
            print('win')
        if rps == 's':
            print('loss')
    
    if comp == 'p':
        if rps == 'r':
            print('loss')
        elif rps == 'p':
            print('draw')
        if rps == 's':
            print('win')
    
    if comp == 's':
        if rps == 'r':
            print('win')
        elif rps == 'p':
            print('loss')
        if rps == 's':
            print('draw')
    print('comp chose', comp)
    cont = input('would u like to continue (y/n):')
    if cont == 'n':
        break
