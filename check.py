"""Exact consistency tests for selected parts of the argument. Python 3.10+."""
from fractions import Fraction as Q
from math import gcd, isqrt
from random import Random
from pathlib import Path
from collections import Counter
from itertools import combinations
import re

def rates():
    p=Q(5,3)
    beta=2-1/p
    assert beta==Q(7,5)
    u=Q(95,100)
    v=Q(46,100)
    assert 2*v<u and beta*v>2-beta
    # For every 0<t<2 the limiting improvement divided by t is
    # beta/((2-beta)*(2-t)), so the infimum is at t=0.
    assert beta/((2-beta)*2)==Q(7,6)
    for t in (Q(1,10**12),Q(1,100),Q(1,2),Q(1),Q(19,10)):
        s=beta*t/(2+(beta-1)*t)
        assert 0<s<1
        assert s/(1-s)/(2-beta)==7*t/(3*(2-t))
        assert 1-(2-t)/(2+(beta-1)*t)==s
    kap=Q(1,10**8)
    sig=Q(1,1000)
    lam=Q(1,10000)
    nu=Q(1,1000)
    theta=Q(1,100000)
    assert 2*kap<sig and 3*theta<nu/4
    assert Q(1,100)-lam>Q(9,1000)>nu
    assert -sig+sig/2+2*kap < -sig/3
    assert 2*kap-lam+2*lam/8<0
    assert 2+sig > (1+kap)*(2-3*sig)
    assert Q(4,3)+8*sig+3*(-Q(1,2)+4*sig)<0
    c=Q(1,10**6)
    margins=[Q(1,100),nu/4-3*theta,Q(1),sig/6,3*lam/4-2*kap,
             min(lam/8,sig/4),Q(1,18)-20*sig/3,sig-2*kap]
    assert min(margins)>c
    assert Q(1,100)-lam>nu
    assert 2*kap+6*sig<8*sig
    # Critical example U=r, t=r^(-1/2). The old interpolation bounds
    # had a positive exponent. Pairing with the input removes it.
    assert 1/p==Q(1,5)+Q(4,5)/2
    assert Q(1,5)*Q(1,2)==Q(1,10)
    assert 1+Q(4,5)*Q(1,2)==beta
    assert (1+Q(1,10))<beta/((2-beta)*2)
    print(f'Checked the iteration and {len(margins)} margins, minimum {min(margins)}.')

def geometry():
    rng=Random(1957)
    def sq(x): return sum(z*z for z in x)
    def minus(x,y): return tuple(a-b for a,b in zip(x,y))
    def dot(x,y): return sum(a*b for a,b in zip(x,y))
    for _ in range(10000):
        x,y,z=[tuple(rng.randrange(-80,81) for _ in range(2)) for j in range(3)]
        if z==y: continue
        X,Y=minus(x,y),minus(x,z)
        n,m=sq(X),sq(Y)
        H2=sq(minus(y,z))
        area=X[0]*Y[1]-X[1]*Y[0]
        d2=Q(area**2,H2)
        assert (n+H2-m)**2==4*H2*(n-d2)
        q=rng.randrange(1,31)
        a=rng.randrange(-q,q+1)
        c=tuple(q*v-a*u for u,v in zip(y,z))
        assert q*m-a*n==(q-a)*sq(x)-2*dot(c,x)+q*sq(z)-a*sq(y)
        g=tuple(2*((q-a)*v-w) for v,w in zip(x,c))
        assert 2*(X[0]*g[1]-X[1]*g[0])==4*q*area
    print('Verified the intersection, integer level and Jacobian identities.')

def contents():
    cases=0
    for q in range(1,24):
        for a in range(-21,22):
            if not a or gcd(a,q)!=1:continue
            for n in range(1,32):
                m=n*n+3
                k=q*m-a*n
                if not k: continue
                assert gcd(n,q)==gcd(k,q)
                assert gcd(m,a)==gcd(k,a)
                for l in (3,7,11,19):
                    if k%l or k%(l*l)==0:continue
                    for v,w,c,d in ((n,m,q,a),(m,n,a,q)):
                        if c%l:continue
                        cases+=1
                        assert v%l==0
                        if c%(l*l)==0:
                            assert v%(l*l)
                            continue
                        roots=[i for i in range(l) if (v+i*c)%(l*l)==0]
                        assert len(roots)==1
                        assert (w+roots[0]*d)%l
    assert cases>500
    print(f'Checked {cases} forced prime-power conditions in both orientations.')

def repeated_radii():
    # Integer H and square n give exact coincidences in the tangency count.
    # Verify the reduction to the translated fractional grid, for both signs.
    count=0
    for s in range(20,90):
        for u in range(2,10):
            for v in range(1,u):
                j,i=(s+u)**2-s*s,(s+v)**2-s*s
                xi=Q(v,u)
                assert i==xi*j+(xi**2-xi)*u*u
                for h in [s//2,2*s+2]:
                    k=(s+u-h)**2-(s-h)**2
                    l=(s+v-h)**2-(s-h)**2
                    assert l==k*xi+v*v-v*u
                    count+=1
    print(f'Checked {count} triples of exactly coincident radius differences.')

def translated_grids():
    # In a block of q consecutive coordinates, changing the numerator
    # by a multiple of q never creates a collision across distinct rows.
    blocks=0
    for q in range(1,65):
        for v in range(q+1):
            if gcd(v,q)!=1: continue
            for start in (-3*q-1,3*q+1):
                vals=[q*i-v*j for j in range(start,start+q) for i in range(-4,5)]
                assert len(set(vals))==len(vals)
                blocks+=1
    print(f'Checked {blocks} complete coprime grid blocks.')

def near_triples():
    # Enclose sqrt(n) in an interval of length 1/S using exact integers.
    # A triple need not have square radii. Test the elimination of H
    # simultaneously on the two sides of sqrt(n).
    S=10**14
    counts=Counter()
    for r in (36,53,90,128):
        for H in (r//2, r//4, 3*r//2, 2*r+1):
            hits=[]
            for n in range(r*r-2*r,r*r+2*r+1):
                b=isqrt(n*S*S)
                assert b*b<=n*S*S<(b+1)**2
                if b%S==0: continue
                assert abs(b-H*S)-1>r*S//3
                m=n+H*H-(2*H*b+S//2)//S
                residual=(n+H*H-m)*S-2*H*b
                if r*max(abs(residual),abs(residual-2*H))<=3*S:
                    hits.append((n,m,b))
            for (n,m,b),(ni,mi,bi),(nj,mj,bj) in combinations(hits,3):
                k,l=mj-m,mi-m
                i,j=ni-n,nj-n
                lo_i,hi_i=bi-b-1,bi-b+1
                lo_j,hi_j=bj-b-1,bj-b+1
                assert 0<lo_i<=hi_i<lo_j
                # Bound k*D_i/D_j+D_i^2-D_i*D_j-l using intervals.
                ends=[Q(k*lo_i,hi_j),Q(k*hi_i,lo_j)]
                lower=min(ends)+Q(lo_i**2-hi_i*hi_j,S*S)-l
                upper=max(ends)+Q(hi_i**2-lo_i*lo_j,S*S)-l
                assert lower<=upper and max(abs(lower),abs(upper))<Q(13,r)
                assert 0<i<j
                counts[H<r]+=1
    assert counts[False]>0 and counts[True]>0
    print(f'Checked {sum(counts.values())} nonsquare near coincidences '
          f'with integer enclosures, split {counts[True]} and {counts[False]}.')

def source():
    body='\n'.join(f.read_text('utf8') for f in Path(__file__).parent.glob('*.tex'))
    labels=Counter(re.findall(r'\\label\{([^}]+)\}',body))
    assert labels and max(labels.values())==1
    assert set(re.findall(r'\\(?:eq)?ref\{([^}]+)\}',body))<=labels.keys()
    assert set(re.findall(r'\\cite\{([^}]+)\}',body))==set(re.findall(r'\\bibitem\{([^}]+)\}',body))
    print('Checked source labels and reference keys.')

if __name__=='__main__':
    rates()
    geometry()
    contents()
    repeated_radii()
    translated_grids()
    near_triples()
    source()
    print('These tests do not certify the analytic estimates or the theorem.')
