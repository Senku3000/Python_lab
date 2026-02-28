#arithmetic behaviour 
a = int(input('enter :'))
b = int(input('enter :'))

'''
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a ** b)
print(a % b)
print(a + b * a)
print(a * b + a)
print(a ** b + a)
print(a + b ** a) '''

a += b
print(a, b)
a -= b
print(a, b)
a *= b
print(a, b)
a **= b
print(a, b)
a /= b
print(a, b)
a //= b
print(a, b)
a %= b
print(a, b)

