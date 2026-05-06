class ITE(Exception):
    def __init__(s, m): s.m = m
    def __str__(s): return "ITRaid Exception: " + s.m

class Pol:
    def gL(s): return 50000000
    def dIR(s): return s.eP() if s.hP() else 0

class Prof:
    def gL(s): return s.mi * 12 * 10
    def dIR(s): return s.gD() if s.hD() else 0

class Per:
    def __init__(s, n, st):
        s.n = n
        s.__st = st
    def gS(s): return s.__st
    def ITR(s): return s.dIR()

class M(Per, Pol):
    def __init__(s, n, st, pn, av):
        Per.__init__(s, n, st)
        s.pn = pn
        s.av = av
    def hP(s): return bool(s.av)
    def eP(s): return sum(s.av.values())

class O(Per, Prof):
    def __init__(s, n, st, q, mi, dv):
        Per.__init__(s, n, st)
        s.q = q
        s.mi = mi
        s.dv = dv
    def hD(s): return bool(s.dv)
    def gD(s): return sum(s.dv.values())

l = [
    M("A", "Minister", "P1", {"H1": 60000000}),
    O("B", "Officer", "PhD", 50000, {"A1": 2000000}),
    M("C", "Minister", "P2", {"H2": 10000000})
]

for p in l:
    try:
        r = p.ITR()
        if r > p.gL():
            if p.gS() == "Minister":
                raise ITE("You have Disproportionate Assets")
            elif p.gS() == "Officer":
                raise ITE("Your Deposits are Locked")
        else:
            print("Good:")
    except ITE as e:
        print(e)