import csv

def f1(d):
    l = []
    open('d.csv', 'w').close()
    for k, v in d.items():
        try:
            if k < 100:
                raise NameError
        except NameError:
            l.append([k, v['n'], v['b']])
        else:
            with open('d.csv', 'a', newline='') as f:
                csv.writer(f).writerow([k, v['n'], v['b']])
    try:
        pass
    finally:
        with open('d.csv', 'r') as f:
            print(f.read())
        print(l)

d = {101: {'n': 'A', 'b': 50}, 99: {'n': 'B', 'b': 20}}
f1(d)