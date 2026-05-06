import csv

# Writing to CSV
with open('student.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    r = [['Roll', 'Name', 'Marks'],[1, 'Amit', 90],[2, 'Senku', 100], [3, 'Sasi', 100]]
    #writer.writerow(['Roll', 'Name', 'Marks']) # Header
    #writer.writerow([1, 'Amit', 90])
    #writer.writerow([2, 'Senku', 100])
    writer.writerows(r)

with open('student.csv', 'a', newline = '') as f:
    entry = [4, 'Rag', 98]
    writer = csv.writer(f)
    writer.writerow(entry)
# Reading from CSV
with open('student.csv', 'r', newline = '') as f:
    reader = csv.reader(f)
    for i in reader:
        print(i)
    print(reader)