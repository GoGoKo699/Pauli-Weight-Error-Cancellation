from itertools import product
from fractions import Fraction as F

def test_cycles():
    for m in range(3,10):
        def cut(b):
            return sum(b[i] != b[i-1] for i in range(m))
        masks = list(product((-1,1), repeat=m))
        best = max(map(cut,masks))
        assert best == m-m%2
        largest = [b for b in masks if cut(b)==best]
        r = F(7,4)
        N = (r*r-1)*m/(2*best)
        weights = [(b,-N/len(largest)) for b in largest]
        weights += [((s,)*m,(1+N+s*r)/2) for s in (-1,1)]
        assert sum(abs(w) for b,w in weights) == 1+2*N
        for i in range(m):
            assert sum(w*b[i] for b,w in weights)==r
            assert sum(w*b[i]*b[i-1] for b,w in weights)==r*r

if __name__ == "__main__":
    test_cycles()
    print("Cycle cut fractions and signed moments verified.")
