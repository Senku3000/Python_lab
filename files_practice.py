import csv
with open('input.csv', 'r', newline = "") as f:
    foo = list(csv.reader(f))
foo.append(['007', 'z', '2027', 'S', '100'])
with open('input.csv', 'w', newline = "") as f:
    writer = csv.writer(f)
    writer.writerows(foo)
with open('input.csv', 'r', newline = "") as f:
    foo = list(csv.reader(f))
print(foo)