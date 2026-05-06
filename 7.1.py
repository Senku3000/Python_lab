class T:
    def gD(s):
        s.ty = input()
        s.sz = input()
        s.c = input()
        s.q = int(input())
        s.r = float(input())

    def pD(s):
        print(s.ty, s.sz, s.c, s.q, s.r)

    def __repr__(s):
        return f"({s.ty}, {s.sz}, {s.c})"

td = {}

def calc(o, n, k):
    td[k] = o
    if len(td) == n:
        t = sum(v.q * v.r for v in td.values())
        print(td)
        print(t)

n = 2
for i in range(n):
    obj = T()
    obj.gD()
    calc(obj, n, i)