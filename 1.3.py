#si and ci
p = int(input('p:'))
r = int(input('r:'))
t = int(input('t:'))
n = int(input('n:'))
si = p * r * t / 100
r_d = r / 100
ci = (p * ((1 + (r_d / n)) ** (n * t))) - p
print(si)
print(ci)