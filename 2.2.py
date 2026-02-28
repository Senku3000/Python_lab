#bmi = wt / (ht ** 2)
wt = int(input('wt:'))
ht = float(input('ht:'))
bmi = wt / (ht ** 2)
print(bmi)
if bmi > 25:
    print('Obese')
elif bmi < 18.5:
    print('under weight')
else:
    print('Normal')