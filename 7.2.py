import string

class S:
    def __init__(s):
        s.sl = "A1 b2.\nC3 d4!"
        s.d = {}

    def C(s):
        s.d['w'] = len(s.sl.split())
        s.d['a'] = sum(c.isalpha() for c in s.sl)
        s.d['n'] = sum(c.isdigit() for c in s.sl)
        s.d['l'] = s.sl.count('\n') + 1

    def U(s, w):
        s.sl = s.sl.replace(w, '')
        s.C()

    def Cv(s):
        s.sl = s.sl.swapcase()

    def D(s):
        s.sl = s.sl.translate(str.maketrans('', '', string.punctuation))
        print(s.sl)
        with open('STORY.txt', 'w') as f:
            f.write(s.sl)

obj = S()

obj.C()
print(obj.d)

obj.U('b2')
print(obj.d)

obj.Cv()
obj.D()