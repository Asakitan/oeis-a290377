from itertools import permutations

def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return c

D=[0]*16
for p in permutations(range(5)):
    term=[(-1)**sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))]
    for i,j in enumerate(p):
        f=[int(i==j)]+[0]*(j+1)
        if i+j>=4:
            f[j+1]=-1
        term=mul(term,f)
    for i,v in enumerate(term):
        D[i]+=v
assert D==[1,0,0,-1,-1,-1,-2,-1,0,2,2,0,1,0,0,-1]
both=mul(D,[v*(-1)**j for j,v in enumerate(D)])
Q=[1,0,-2,-5,-1,5,8,-1,-6,-10,2,2,5,0,0,-1]
assert both[::2]==Q and all(v==0 for v in both[1::2])

def subsets(n):
    L=2*n
    full=(1<<L)-1
    nbr=[sum(1<<p for p in {(i+j)%L for j in (-2,-1,0,1,2)}) for i in range(L)]
    def dominates(S):
        cover=0
        while S:
            bit=S&-S
            cover|=nbr[bit.bit_length()-1]
            S-=bit
        return cover==full
    return sum(dominates(S) and all(not dominates(S^(1<<i)) for i in range(L) if S>>i&1)
               for S in range(1,full+1))
a=[]
for n in range(8):
    v=-n*Q[n]-sum(Q[j]*a[n-j] for j in range(1,n+1))
    a.append(v)
    if n>=2:
        assert v==subsets(n)
print("5-state determinant, even section, and brute-force n=2..7 passed:",a[2:])
