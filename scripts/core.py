import cmath,math
from shapely.geometry import Polygon
from shapely.ops import unary_union
from shapely.geometry.polygon import orient
T=(1+5**.5)/2; s=math.sin(math.pi/5); c72=math.cos(2*math.pi/5); L=T+2
Z=[cmath.exp(1j*math.pi*k/5) for k in range(10)]
BT=[0,3,2,5,8,7]; BB=[0,3,4,5,8,9]
def walk(w,d=0,o=0j,r=0):
    p=[o]
    for i in range(6): p.append(p[-1]+Z[(d+w[(i+r)%6]-w[r])%10])
    assert abs(p[-1]-p[0])<1e-9; return p[:-1]
def P(p): return Polygon([(z.real,z.imag) for z in p])
def ring_h(j):
    C=[0j]
    for x in j: C.append(C[-1]+L*Z[x%10])
    assert abs(C[-1])<1e-9; C=C[:-1]; n=len(j)
    D=[[c+T*Z[k] for k in range(10)] for c in C]
    B=[]
    for i in range(n):
        p=walk(BT,j[i]); t=C[i]+T*Z[j[i]%10]; B.append([v+t-p[5] for v in p])
    return dict(n=n,j=[x%10 for x in j],C=C,D=D,B=B)
def heads(g):
    j=[0]
    for x in g[1:]: j.append((j[-1]+3-x)%10)
    return j
def gaps(j): return [3-((j[i]-j[i-1]+5)%10-5) for i in range(len(j))]
def ring(g): return ring_h(heads([int(x) for x in g]))
def void(R):
    U=unary_union([P(p).buffer(1e-7,join_style=2) for p in R['D']+R['B']])
    assert len(U.interiors)==1; return orient(Polygon(U.interiors[0]).buffer(1e-7,join_style=2))
def vlist(R):
    # section 7.1 list
    e=[];n=R['n'];g=gaps(R['j']);z=R['B'][0][4];z0=z
    for i in range(n):
        ds=[R['j'][i]]+[(R['j'][i]+1-r)%10 for r in range(g[(i+1)%n])]
        for d in ds: e.append((z,d)); z=z+Z[d]
    assert abs(z-z0)<1e-9; return e
def fill(V,edges,limit=10**6):
    """exact cover style: most constrained edge"""
    cnt=[0]
    key=lambda z,d:(round(z.real,4)+0.,round(z.imag,4)+0.,d)
    def rec(E,Rm,out):
        cnt[0]+=1
        if cnt[0]>limit: raise TimeoutError
        if not E: return out
        best=None
        for z,d in E.values():
            o=[]
            for w,nm in((BT,'T'),(BB,'B')):
                for r in range(3):
                    p=walk(w,d,z,r)
                    if P(p).difference(Rm).area<1e-6:o.append((nm,p))
            if best is None or len(o)<len(best): best=o
            if not o: return None
        for nm,p in best:
            E2=dict(E)
            for i in range(6):
                a,b=p[i],p[(i+1)%6]; d=round(cmath.phase(b-a)/(math.pi/5))%10
                if key(a,d) in E2: del E2[key(a,d)]
                else: E2[key(b,(d+5)%10)]=(b,(d+5)%10)
            r=rec(E2,Rm.difference(P(p).buffer(1e-7,join_style=2)),out+[(nm,p)])
            if r is not None: return r
        return None
    return rec({key(z,d):(z,d) for z,d in edges},V.buffer(1e-6,join_style=2),[]),cnt[0]
def shoe(p): return abs(sum((p[i].conjugate()*p[(i+1)%len(p)]).imag for i in range(len(p))))/2
