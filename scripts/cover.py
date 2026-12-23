"""The cover pattern: a girih tiling by decagons, bowties and bobbins, with interlaced bands.

run() finds a tiling with ten-fold mirror symmetry around a central decagon. art() draws the
classical girih lines: two bands cross at the middle of every side, at 54 degrees to the side,
and pass over and under in turn. Usage: python scripts/cover.py  (writes assets/cover/pattern.svg).
The cover page itself is scripts/cover.html; print it to PDF with a browser.
"""
from collections import defaultdict
from pathlib import Path
import cmath,math,random,sys,time
Z=[cmath.exp(1j*math.pi*k/5) for k in range(10)]
DE=list(range(10));BT=[0,3,2,5,8,7];BB=[0,3,4,5,8,9]
W={'d':DE,'t':BT,'b':BB}
def place(k,r,e,a):   # tile k with side r running from a in direction e
    w=W[k];n=len(w);p=[a]
    for i in range(n-1): p.append(p[-1]+Z[(e+w[(r+i)%n]-w[r])%10])
    return p
OPT=[('d',0)]+[(k,r) for k in 'tb' for r in range(3)]
def parts(k,p,r):
    if k!='t': return [p]
    q=[p[(i-r)%6] for i in range(6)];return [[q[0],q[1],q[2],q[5]],[q[5],q[2],q[3],q[4]]]
def cr(a,b): return a.real*b.imag-a.imag*b.real
def sep(A,B):
    for P,Q in((A,B),(B,A)):
        for i in range(len(P)):
            u=P[i];v=P[(i+1)%len(P)]-u
            if all(cr(v,q-u)<1e-6 for q in Q): return True
    return False
key=lambda z:(round(z.real*200),round(z.imag*200))
class T:
    def __init__(s,k,p,pt): s.k=k;s.p=p;s.pt=pt;s.c=sum(p)/len(p)
def hit(A,B): return abs(A.c-B.c)<3.3 and any(not sep(a,b) for a in A.pt for b in B.pt)
def orbit(t,N):
    o={}
    for m in(0,1):
        for r in range(N):
            f=(lambda z:z.conjugate()*cmath.exp(2j*math.pi*r/N)) if m else (lambda z:z*cmath.exp(2j*math.pi*r/N))
            p=[f(z) for z in t.p];pt=[[f(z) for z in q] for q in t.pt]
            if m: p=p[::-1];pt=[q[::-1] for q in pt]
            u=T(t.k,p,pt);o[key(u.c)]=u
    return list(o.values())
def run(N,R,seed,pd,tmax=20):
    random.seed(seed);t0=time.time()
    c=[cmath.exp(1j*math.pi*k/5)*(1+5**.5)/2 for k in range(10)]
    if N==5 and seed%2: c=[z*cmath.exp(1j*math.pi/10) for z in c]
    # keep directions multiples of 36 degrees: rotate so that sides are along Z
    s=c[1]-c[0];c=[z/s for z in c];o0=T('d',c,[c]);tiles=[o0]
    E={}
    def edges(t): return [(t.p[i],t.p[(i+1)%len(t.p)]) for i in range(len(t.p))]
    def add(ts):
        for t in ts:
            tiles.append(t)
            for a,b in edges(t): E[(key(a),key(b))]=(a,b)
    def rem(ts):
        for t in ts:
            tiles.pop()
            for a,b in edges(t): del E[(key(a),key(b))]
    tiles.clear();add([o0])
    def opts(a,b):
        d=b-a;e=round(cmath.phase(a-b)/(math.pi/5))%10;r=[]
        for k,q in OPT:
            p=place(k,q,e,b);t=T(k,p,parts(k,p,q))
            if any(hit(t,u) for u in tiles): continue
            o=orbit(t,N)
            if any(hit(o[0],u) for u in o[1:]): continue
            r.append(o)
        return r
    def openE(): return [(a,b) for (x,y),(a,b) in E.items() if (y,x) not in E and abs(a+b)/2<R]
    sys.setrecursionlimit(5000);cnt=[0]
    def rec():
        cnt[0]+=1
        if time.time()-t0>tmax: return None
        O=openE()
        if not O: return True
        m=min(abs(a+b) for a,b in O);best=None
        near=sorted((e for e in O if (e[0]+e[1]).imag>=-1e-6),key=lambda e:abs(e[0]+e[1]))[:5]
        for a,b in near:
            r=opts(a,b)
            if best is None or len(r)<len(best): best=r
            if len(r)<2: break
        random.shuffle(best);best.sort(key=lambda o:0 if o[0].k=='d' and random.random()<pd else 1)
        for o in best:
            add(o);z=rec()
            if z is not False: return z
            rem(o)
        return False
    z=rec();return z,tiles,cnt[0]
NAVY,TEAL,GOLD,RUST,SKY,IVORY,INK,SPOOL,DEEP='#15386b','#1c8f92','#e3a93c','#b5432e','#7fc3cf','#f8eed6','#0d1f3a','#2ba3a0','#0f5f74'
COL={(1,3):GOLD,(1,4):SKY,(1,5):SKY,(2,4):SPOOL};SIG=defaultdict(int)
def inter(a,u,b,v):
    d=u.real*v.imag-u.imag*v.real
    if abs(d)<1e-6: return None
    w=b-a;return a+u*((w.real*v.imag-w.imag*v.real)/d)
def art(tiles,box,W=.115,O=.028,S=100):
    x0,y0,x1,y1=box;P=lambda z:f'{(z.real-x0)*S:.1f} {(y1-z.imag)*S:.1f}'
    path=lambda p,c=True:'M'+'L'.join(P(z) for z in p)+('Z' if c else '')
    o=[];star=[];V=defaultdict(list);seg=[];cr={};tri=[];link=[]
    for k,p in tiles:
        n=len(p);c=sum(p)/n
        if not(x0-3<c.real<x1+3 and y0-3<c.imag<y1+3): continue
        M=[(p[i]+p[(i+1)%n])/2 for i in range(n)];d=[p[(i+1)%n]-p[i] for i in range(n)];r=cmath.rect(1,math.radians(54));out=[]
        ray=lambda i,f:d[i]*r if f else -d[i]*r.conjugate()   # from side i toward its end (f) or its start
        rx=[j for j in range(n) if (d[j-1].conjugate()*d[j]).imag<-1e-6]   # the two inward corners of a bowtie
        Kw={}
        for j in rx: Kw[j]=inter(M[j],ray(j,0),M[(j+2)%n],ray((j+2)%n,1));seg.append([M[j],Kw[j],M[(j+2)%n]]);tri.append([M[j],M[(j+1)%n],M[(j+2)%n],Kw[j]])
        for i in range(n):
            j=(i+1)%n;out.append(M[i])
            if j in rx: V[key(p[j])].append((p[j],k,[M[i],Kw[(j+3)%n],Kw[j],M[j]]))
            else:
                K=inter(M[i],ray(i,1),M[j],ray(j,0))
                if K is not None: out.append(K)
                q=[M[i]]+([K] if K is not None else [])+[M[j]];seg.append(q);V[key(p[j])].append((p[j],k,q))
            m=1j*d[i];cr[key(M[i])]=(M[i],m*cmath.rect(1,math.radians(36)))
        if rx: link.append([key(p[j]) for j in rx]);continue
        star.append((k,c,out,d[0]))
    for k,c,q,d in star:
        o.append(f'<path d="{path(q)}" fill="{NAVY if k=='d' else DEEP}"/>')
        if k=='d':
            T=1.618034
            u=d/abs(d)*-1j
            for R1,R2,f,rot in((1.06,.62,GOLD,0),(.80,.47,NAVY,0),(.56,.33,SKY,0),(.2,.2,GOLD,0)):
                pts=[c+u*cmath.rect(R1 if i%2==0 else R2,math.pi*i/10) for i in range(20)];o.append(f'<path d="{path(pts)}" fill="{f}"/>')
    o.append(f'<path d="{"".join(path(t) for t in tri)}" fill="{RUST}"/>')
    par={v:v for v in V}
    def root(v):
        while par[v]!=v: v=par[v]
        return v
    for u,v in link: par[root(u)]=root(v)
    comp=defaultdict(list)
    for v in V: comp[root(v)].append(v)
    for vs in comp.values():
        sg=(len(vs),sum(len(V[v]) for v in vs));SIG[sg]+=1;f=COL.get(sg,DEEP)
        for v in vs:
            l=V[v];z=l[0][0];q=sorted((w for t in l for w in t[2]),key=lambda w:cmath.phase(w-z))
            o.append(f'<path d="{path(q)}" fill="{f}" stroke="{f}" stroke-width="1"/>')
    J='fill="none" stroke-linejoin="miter" stroke-miterlimit="6"'
    allp=''.join(path(q,False) for q in seg)
    o.append(f'<path d="{allp}" {J} stroke-linecap="round" stroke="{INK}" stroke-width="{(W+2*O)*S:.1f}"/><path d="{allp}" {J} stroke-linecap="round" stroke="{IVORY}" stroke-width="{W*S:.1f}"/>')
    e=(W/2+O)/math.sin(math.radians(72))+W*.36
    ov,ov2=[''.join(path([m-u/abs(u)*h,m+u/abs(u)*h],False) for m,u in cr.values()) for h in (e,e+.02)]
    o.append(f'<path d="{ov}" fill="none" stroke="{INK}" stroke-width="{(W+2*O)*S:.1f}"/><path d="{ov2}" fill="none" stroke="{IVORY}" stroke-width="{W*S:.1f}"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {(x1-x0)*S:.0f} {(y1-y0)*S:.0f}">'+''.join(o)+'</svg>'
if __name__=='__main__':
    ok,tiles,_=run(10,14.5,0,.95,60)
    assert ok
    out=Path(__file__).resolve().parents[1]/'assets/cover/pattern.svg'
    out.write_text(art([(t.k,t.p) for t in tiles],(-7.4,-10.4,7.4,6.4)))
