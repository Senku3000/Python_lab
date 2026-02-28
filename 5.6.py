import csv
l = [['reg_no', 'name', 'year', 'section', 'total_marks'],
     [1, 'a', 2026, 'A', 100],
     [2, 'b', 2026, 'B', 99],
     [3, 'c', 2025, 'C', 90]]
with open('input.csv', 'w', newline = '') as f:
    w = csv.writer(f)
    w.writerows(l)
foo = []
with open('input.csv', 'r', newline = '') as f:
    r = csv.reader(f)
    for i in r:
        foo.append(i)
with open('input1.csv', 'w', newline = '') as f:
    w = csv.writer(f)
    w.writerows(foo)