class A:
    def __init__(s, an, b):
        s._an = an
        s._b = b

class SB(A):
    def __init__(s, an, b):
        super().__init__(an, b)
    
    def d(s, a):
        if a > 0: s._b += a
    
    def w(s, a):
        if s._b - a > 1000: s._b -= a
        else: print("Error")
    
    def ci(s):
        s._b += s._b * 0.04

class FD(A):
    def __init__(s, an, p, b):
        super().__init__(an, b)
        s.p = p
    
    def ci(s):
        return s._b * 0.0825 * s.p
    
    def c(s):
        s._b += s.ci()
        return s._b

class C:
    def __init__(s, i, n, ad):
        s.i = i
        s.n = n
        s.ad = ad
        s.sb = None
        s.fd = None
    
    def cA(s, t, an, b, p=0):
        if t == 'SB': s.sb = SB(an, b)
        elif t == 'FD': s.fd = FD(an, p, b)
    
    def t(s, t, a=0):
        if t == 'w' and s.sb: s.sb.w(a)
        elif t == 'd' and s.sb: s.sb.d(a)
        elif t == 'ci' and s.sb: s.sb.ci()
        elif t == 'c' and s.fd: return s.fd.c()

class BD:
    @staticmethod
    def m():
        cl = [C(1, 'X', 'Y'), C(2, 'Z', 'W')]
        cl[0].cA('SB', 101, 5000)
        cl[0].t('d', 1000)
        cl[0].t('w', 2000)
        cl[0].t('ci')
        print(cl[0].sb._b)
        
        cl[1].cA('FD', 102, 10000, 2)
        print(cl[1].t('c'))

BD.m()