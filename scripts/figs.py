from core import *
from pathlib import Path
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import Polygon as MP, Circle, Arc
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12,'svg.fonttype':'path'})
DEC='#cfe4f7';CON='#8397a8';BOW='#f6b44b';BOB='#4fbfae';VOID='#e3f5e3';INK='#1f2d3a';RED='#c8242b';MUT='#5b6b78'
def poly(ax,p,fc,ec=INK,lw=1.1,**k): ax.add_patch(MP([(z.real,z.imag) for z in p],closed=True,fc=fc,ec=ec,lw=lw,**k))
def fin(ax,x0,x1,y0,y1): ax.set_xlim(x0,x1);ax.set_ylim(y0,y1);ax.set_aspect('equal');ax.axis('off')
def save(f,n): [f.savefig(OUT/f'{n}.{e}',bbox_inches='tight',facecolor='white') for e in ('svg','pdf')];plt.close(f)
def cen(p): c=P(p).centroid; return complex(c.x,c.y)
def vpts(V): return [complex(*q) for q in list(V.exterior.coords)[:-1]]
def arrow(ax,a,b,c=INK,lw=1.8,ms=14,**k): ax.annotate('',xy=(b.real,b.imag),xytext=(a.real,a.imag),arrowprops=dict(arrowstyle='-|>',color=c,lw=lw,mutation_scale=ms,shrinkA=0,shrinkB=0,**k))
def txt(ax,z,t,**k): k={**dict(ha='center',va='center',color=INK),**k};ax.text(z.real,z.imag,t,**k)
def draw(ax,R,label=True,tiles=None,fs=9,rot=0,vv=True,hl=()):
    r=cmath.exp(1j*rot); q=lambda p:[z*r for z in p]
    if vv: poly(ax,q(vpts(void(R))),VOID,ec='none')
    for i,p in enumerate(R['D']): poly(ax,q(p),'#ffd9d9' if i in hl else DEC,lw=.9)
    for p in R['B']: poly(ax,q(p),CON,lw=.9)
    for nm,p in tiles or []: poly(ax,q(p),BOW if nm=='T' else BOB,lw=1)
    if label:
        for i,c in enumerate(R['C']): txt(ax,c*r,str(i),fontsize=fs)
    a=[z*r for p in R['D']+R['B'] for z in p]; x=[z.real for z in a];y=[z.imag for z in a]
    fin(ax,min(x)-.3,max(x)+.3,min(y)-.3,max(y)+.3)
def ang(p,i):
    n=len(p);return round(math.degrees(cmath.phase((p[i-1]-p[i])/(p[(i+1)%n]-p[i])))%360)
OUT=Path(__file__).resolve().parent.parent/'assets'/'figures'
H=[0,0,1,3,4,6,6];E=[5,5,6,8,9,1,1];O=[5,5,5,7,9,9,1,1];rho=T*T*s
Rm=ring_h(H+E)
def f_tiles():
    f,a=plt.subplots(1,3,figsize=(12,4.6),gridspec_kw=dict(width_ratios=[1,1.4,2.6]))
    for ax,p,fc,t in((a[0],walk(BT),BOW,'Bowtie\n(6 sides, not convex)'),(a[1],walk(BB),BOB,'Bobbin\n(6 sides, convex)'),(a[2],[T*z for z in Z],DEC,'Decagon\n(10 sides, regular)')):
        poly(ax,p,fc,lw=1.8);c=cen(p)
        for i,v in enumerate(p):
            d=1j*0+(p[i-1]-v)/abs(p[i-1]-v)+(p[(i+1)%len(p)]-v)/abs(p[(i+1)%len(p)]-v)
            A=ang(p,i); d=d/abs(d)*(-1 if A>180 else 1)
            if p is not None and len(p)==10 and i%5: continue
            if len(p)==6: 
                txt(ax,v-d*.25 if A<180 else v+ -d*.32,f'{A}°',fontsize=11,color=RED if A>180 else INK)
            else: txt(ax,v+d*.42,f'{A}°',fontsize=11)
        x=[z.real for z in p];y=[z.imag for z in p]
        fin(ax,min(x)-.45,max(x)+.45,min(y)-.4,max(y)+.35);ax.set_title(t,fontsize=13)
    save(f,'01_shapes')
def f_compass():
    f,a=plt.subplots(1,2,figsize=(12,5.6));ax=a[0]
    ax.add_patch(Circle((0,0),1,fc='none',ec='#c5d0d8',ls='--'))
    for k in range(10):
        arrow(ax,0j,Z[k],c=RED if k in(0,1) else INK);txt(ax,Z[k]*1.17,str(k),fontsize=16,weight='bold');txt(ax,Z[k]*1.42,f'{36*k}°',fontsize=10,color=MUT)
    ax.add_patch(Arc((0,0),.8,.8,theta1=0,theta2=36,color=RED,lw=1.5));txt(ax,.53*cmath.exp(1j*math.pi/10),'36°',color=RED,fontsize=11)
    fin(ax,-1.6,1.6,-1.55,1.55);ax.set_title('The ten directions: digit k means angle 36k°',fontsize=13)
    ax=a[1];p=walk(BT);poly(ax,p,'#fdebcb',ec='none')
    for i in range(6):
        x,y=p[i],p[(i+1)%6];arrow(ax,x,y,lw=2.2);d=(y-x);txt(ax,(x+y)/2-d*1j*-.0+d*-1j*.14,str(BT[i]),fontsize=16,weight='bold',color=RED)
    off=[-.13-.1j,.13-.1j,.18+0j,.13+.1j,-.13+.1j,-.18+0j]
    for i,v in enumerate(p): txt(ax,v+off[i],'V'+'₀₁₂₃₄₅'[i],fontsize=12,color=MUT)
    fin(ax,-.5,1.5,-.35,2.2);ax.set_title('Walking the bowtie: directions 0, 3, 2, 5, 8, 7',fontsize=13)
    save(f,'02_directions')
def f_golden():
    f,a=plt.subplots(1,2,figsize=(12,4.8));ax=a[0]
    A=0j;B=1+0j;C=T*cmath.exp(1j*2*math.pi/5);D=B+(C-B)/T**2  # BC=tau, so BD=1/tau and CD=1
    poly(ax,[A,B,C],'#eef4fa',lw=1.6);ax.plot([A.real,D.real],[A.imag,D.imag],color=RED,lw=2)
    for z,t in((A-.09-.05j,'A'),(B+.09-.05j,'B'),(C+.08j,'C'),(D+.11+.03j,'D')): txt(ax,z,t,fontsize=14,weight='bold')
    txt(ax,.5-.09j,'1');txt(ax,C/2-.12,'x');txt(ax,(D+C)/2+.1,'1');txt(ax,(B+D)/2+.17,'x − 1');txt(ax,D*.62+.1*Z[1]*1j,'1',color=RED)
    for v,u,w,l,r in((A,B,D,'36°',.36),(A,D,C,'36°',.45),(B,C,A,'72°',.2),(C,A,B,'36°',.42)):
        d=(u-v)/abs(u-v)+(w-v)/abs(w-v);txt(ax,v+d/abs(d)*r,l,fontsize=9,color=MUT)
    fin(ax,-.4,1.6,-.25,1.7);ax.set_title('Golden triangle: x/1 = 1/(x − 1), so x = τ',fontsize=13)
    ax=a[1];p=[T*z for z in Z];poly(ax,p,DEC,lw=1.5)
    for z in p: ax.plot([0,z.real],[0,z.imag],color='#8fb3d1',lw=.9)
    poly(ax,[0j,p[0],p[1]],'#9cc6ea',lw=1.6);txt(ax,(p[0]+p[1])/2+.15+.08j,'1',fontsize=13);txt(ax,p[0]/2-.12j,'τ',fontsize=14);txt(ax,.62*cmath.exp(1j*math.pi/10),'36°',fontsize=10)
    m=(p[2]+p[3])/2;ax.plot([0,m.real],[0,m.imag],color=RED,lw=2);txt(ax,m*.62+.14,'ρ',color=RED,fontsize=15)
    fin(ax,-1.9,2,-1.75,1.75);ax.set_title('Decagon: 10 golden triangles',fontsize=13);save(f,'03_golden')
def f_joint():
    f,ax=plt.subplots(figsize=(10,5));p=walk(BT);c0=(c72-T)+1j*T*s;c1=(1-c72+T)+1j*T*s
    poly(ax,[c0+T*z for z in Z],DEC);poly(ax,[c1+T*z for z in Z],DEC);poly(ax,p,BOW)
    for i in(1,2,4,5): x,y=p[i],p[(i+1)%6];ax.plot([x.real,y.real],[x.imag,y.imag],color=RED,lw=4)
    for i,o in enumerate((-.0-.18j,0-.18j,.22+.17j,0+.18j,0+.18j,-.22+.17j)): txt(ax,p[i]+o,'V'+'₀₁₂₃₄₅'[i],fontsize=11)
    ax.plot([c0.real,c1.real],[c0.imag]*2,'o--',color=INK,lw=1,ms=5)
    txt(ax,c0+.0+.2j,'C₀');txt(ax,c1+.2j,'C₁');txt(ax,c0+T/2-.15j,'τ',fontsize=14);txt(ax,c1-T/2-.15j,'τ',fontsize=14)
    y=-.95;ax.annotate('',xy=(c1.real,y),xytext=(c0.real,y),arrowprops=dict(arrowstyle='<->',color=INK));txt(ax,.5+1j*(y-.18),'L = τ + (2 − τ) + τ = τ + 2 ≈ 3.618',fontsize=13)
    ax.annotate('waist 2 − τ ≈ 0.382',xy=(.5,T*s),xytext=(.5,2.75),ha='center',arrowprops=dict(arrowstyle='->',color=MUT),fontsize=11)
    fin(ax,-3,4,-1.35,2.95);save(f,'04_joint')
def f_gaps():
    f,a=plt.subplots(1,5,figsize=(15,4.0))
    for g,ax in zip(range(1,6),a):
        # arrive heading 0 at D; depart heading 3-g
        t=3-g;D=[T*z for z in Z];poly(ax,D,DEC)
        q=lambda j,c:[v+c+T*Z[j%10]-walk(BT,j%10)[5] for v in walk(BT,j%10)]
        poly(ax,q(0,-L+0j),CON);poly(ax,q(t,0j),CON)
        arrow(ax,-2.6+0j,-.15+0j,lw=2);arrow(ax,0j,2.5*Z[t%10],lw=2)
        # inside edges: from angle 36(t+1) to 144
        for k in range(t+1,4):
            x,y=D[k%10],D[(k+1)%10];ax.plot([x.real,y.real],[x.imag,y.imag],color='#1c8a3c',lw=5);txt(ax,(x+y)/2*1.24,str(4-k),color='#1c8a3c',fontsize=11)
        fin(ax,-2.8,2.8,-2.8,2.8);ax.set_title(f'gap g = {g}\nturn 3 − g = {t:+d}'.replace('-','−').replace('+0','0'),fontsize=12)
    save(f,'05_gaps')
def f_five():
    f,a=plt.subplots(1,3,figsize=(15,5));
    for ax,g,t in zip(a,('11111','12221222','123133123133'),('n = 5','n = 8','n = 12')):
        try: R=ring(g)
        except AssertionError: print('noclose',g);continue
        sol,_=fill(void(R),vlist(R));draw(ax,R,tiles=sol);ax.set_title(f'{t}, gap code {g}',fontsize=12);print(g,sum(x[0]=='T' for x in sol),sum(x[0]=='B' for x in sol))
    save(f,'06_filled')
def f_ring14():
    f,a=plt.subplots(1,2,figsize=(14,6),gridspec_kw=dict(width_ratios=[1.5,1]));ax=a[0];draw(ax,Rm,fs=11,hl=(0,7));ax.set_title('A ring of 14 decagons',fontsize=13)
    passage(a[1],False);save(f,'07_ring14')
def f_passage(): f,ax=plt.subplots(figsize=(7,5));passage(ax,True);save(f,'52_passage')
def passage(ax,detail):
    poly(ax,vpts(void(Rm)),VOID,ec='none')
    for i in(0,7): poly(ax,Rm['D'][i],'#ffd9d9')
    A=-.5+1j*rho;B=.5+1j*rho;dl=(7-4*T)/2+1j*s/T
    ax.plot([A.real,B.real],[A.imag]*2,color=INK,lw=4)
    if detail: ax.plot([(A+dl).real,(B+dl).real],[(A+dl).imag]*2,color=INK,lw=4)
    Q=1j*(rho+s/T)
    if detail: ax.plot([0,0],[rho,Q.imag],'--',color=RED);ax.plot(0,Q.imag,'o',color=RED,ms=8)
    for z,t in((A-.07j,'A'),(B-.07j,'B'),(A+dl+.07j,'C'),(B+dl+.07j,'D'))[:4 if detail else 2]: txt(ax,z,t,fontsize=14)
    if detail: txt(ax,Q+.08j,'Q',color=RED,fontsize=14);txt(ax,.24+1j*(rho+.18),'a ≈ 0.363',color=RED,fontsize=11)
    txt(ax,1j*(rho-.2),'decagon 0');txt(ax,.26+1j*(rho+.6),'decagon 7')
    ax.set_xlim(-1,1.3);ax.set_ylim(rho-.35,rho+.8);ax.set_aspect('equal');ax.set_xticks([]);ax.set_yticks([]);ax.set_title('The narrow passage, enlarged',fontsize=13)
def f_six():
    f,a=plt.subplots(2,3,figsize=(13,7.6));A=-.5+1j*rho
    for r in range(2):
        for k in range(3):
            ax=a[r][k];p=walk((BT,BB)[r],0,A,k);poly(ax,vpts(void(Rm)),VOID,ec='none')
            for i in(0,7): poly(ax,Rm['D'][i],DEC)
            for i in(0,6,13,7): poly(ax,Rm['B'][i],CON)
            poly(ax,p,(BOW,BOB)[r],lw=1.8,alpha=.9);I=P(p).intersection(P(Rm['D'][7]))
            for g in getattr(I,'geoms',[I]):
                if g.area>1e-6: ax.add_patch(MP(list(g.exterior.coords),fc='none',ec=RED,hatch='////',lw=0))
            ax.plot([-.5,.5],[rho,rho],color=INK,lw=5);ax.plot(0,rho+s/T,'o',color=RED,ms=9,mec='white')
            ax.text(-.6,rho-.2,'A',fontsize=13,ha='center');ax.text(.6,rho-.2,'B',fontsize=13,ha='center')
            fin(ax,-2.3,2.5,rho-.6,rho+2.2);ax.set_title(f"{('Bowtie','Bobbin')[r]}, position {k+1}",fontsize=13)
    save(f,'08_six_placements')
def f_clear():
    f,a=plt.subplots(1,2,figsize=(13,4.8));ax=a[0]
    R2=(3+T)**.5/2
    for c in(0j,L+0j): poly(ax,[c+T*z for z in Z],DEC);ax.add_patch(Circle((c.real,0),T,fc='none',ec='#2c6fa8',ls='--',lw=1.5));ax.plot(c.real,0,'o',color=INK,ms=4)
    q=walk(BT);q=[v+T-q[5] for v in q];poly(ax,q,CON);ax.add_patch(Circle((L/2,0),R2,fc='none',ec=RED,ls='--',lw=1.5));ax.plot(L/2,0,'o',color=RED,ms=4)
    txt(ax,-.1+.25j,'disk τ ≈ 1.618',fontsize=10);txt(ax,L/2+1.27j,'disk R ≈ 1.0745',color=RED,fontsize=10);fin(ax,-1.8,5.5,-1.8,1.8);ax.set_title('Put every piece inside a disk',fontsize=13)
    ax=a[1];U,V,X=0j,L+0j,1.95+3.1j;M=(U+V)/2
    for x,y,c in((U,V,INK),(X,U,INK),(X,V,INK),(X,M,RED)): ax.plot([x.real,y.real],[x.imag,y.imag],color=c,lw=2)
    for z,t in((U-.2,'U'),(V+.2,'V'),(X+.2j,'X'),(M-.22j,'M')): txt(ax,z,t,fontsize=14)
    txt(ax,.62+1.6j,'≥ d',fontsize=12);txt(ax,3.15+1.6j,'≥ d',fontsize=12);txt(ax,2.05+1.4j,'?',color=RED,fontsize=15);txt(ax,.9-.2j,'L/2');txt(ax,2.8-.2j,'L/2');fin(ax,-.5,4.2,-.5,3.5);ax.set_title('Median: |XM|² = ½(|XU|² + |XV|²) − L²/4',fontsize=13);save(f,'09_clearance')
def f_family():
    f,a=plt.subplots(3,1,figsize=(11,11))
    for ax,k in zip(a,(0,1,3)):
        draw(ax,ring_h([0,0]+[1]*(k+1)+[3,4]+[6]*(k+2)+E),rot=-math.pi/5,hl=(0,7+2*k));ax.set_title(f'k = {k}: {14+2*k} decagons, room for {12+4*k} bowties + {17+5*k} bobbins',fontsize=12);ax.set_xlim(-11,23.5)
    save(f,'10_family')
def f_three():
    f,a=plt.subplots(1,3,figsize=(15,5.6))
    for ax,g,t in zip(a,('121243121243','121252122143','122125122125'),('11 bowties + 16 bobbins','10 bowties + 18 bobbins','9 bowties + 20 bobbins')):
        draw(ax,ring(g));ax.set_title(f'{g}\narea of {t}',fontsize=12)
    save(f,'11_three_failures')
def f_corner():
    f,a=plt.subplots(1,2,figsize=(12,3.6));ax=a[0]
    ax.add_patch(MP([(-1.6,0),(1.6,0),(1.6,-.8),(-1.6,-.8)],fc=DEC,ec='none'));ax.plot([-1.6,1.6],[0,0],color=INK,lw=2.5)
    poly(ax,[0j,1.3+0j,1.3*Z[2]],BOB);poly(ax,[0j,1.3*Z[2],1.3*Z[4]],BOW);txt(ax,.62*cmath.exp(1j*math.pi/5),'72°');txt(ax,.62*cmath.exp(1j*.6*math.pi),'72°');txt(ax,-.85+.22j,'36° left over',color=RED,fontsize=11);ax.plot(0,0,'o',color=RED,ms=8)
    fin(ax,-1.7,1.7,-.8,1.4);ax.set_title('A corner in the middle of a side: 180° cannot be made',fontsize=12)
    ax=a[1]
    for k,c in((0,'#8fd6cb'),(2,BOW),(4,BOB),(6,BOW),(8,BOB)): poly(ax,[0j,1.2*Z[k],1.2*Z[(k+2)%10]],c);txt(ax,.62*Z[k+1],'72°')
    ax.plot(0,0,'o',color='#1c8a3c',ms=8);fin(ax,-1.4,1.4,-1.3,1.3);ax.set_title('Corner to corner: 5 × 72° = 360° works',fontsize=12);save(f,'12_corner_rule')
def f_area():
    f,ax=plt.subplots(figsize=(10,6));draw(ax,Rm,label=False);poly(ax,Rm['C'],'none',ec=RED,lw=2.4)
    r=Rm;n=14;g=gaps(r['j'])
    for i,c in enumerate(r['C']):
        for k in range(g[i]+3): z=c+T*Z[(r['j'][i]+k)%10];ax.plot([c.real,z.real],[c.imag,z.imag],color='#2c6fa8',lw=.8)
        ax.plot(c.real,c.imag,'o',color=RED,ms=5)
    ax.set_title('Void = red center polygon − decagon triangles − half bowties',fontsize=13);save(f,'13_area')
def f_cert():
    R=ring('121243121243');l=vlist(R)
    opt=lambda e,a:walk(BT if a<3 else BB,e[1],e[0],a%3)
    def place(l,p):
        l=list(l);un=[]
        for i in range(6):
            a,b=p[i],p[(i+1)%6];d=round(cmath.phase(b-a)/(math.pi/5))%10;m=[q for q in l if abs(q[0]-a)<1e-6 and q[1]==d]
            if m:l.remove(m[0])
            else:un.append((b,(d+5)%10))
        return l+un
    f,a=plt.subplots(1,3,figsize=(15,5.8));tl=[]
    for ax,e,o,t in zip(a,(11,38,40),(1,2,None),('Root: look at side 11','Path 1: a bowtie is placed, look at side 38','Path 12: a second bowtie, look at side 40')):
        draw(ax,R,tiles=tl);z,d=l[e];w=z+Z[d];ax.plot([z.real,w.real],[z.imag,w.imag],color=RED,lw=4.5);ax.add_patch(Circle(((z+w).real/2,(z+w).imag/2),.95,fc='none',ec=RED,lw=1.4));ax.set_title(t,fontsize=12)
        if o is not None: p=opt(l[e],o);l=place(l,p);tl=tl+[('T' if o<3 else 'B',p)]
    save(f,'15_path12')
def f_tree():
    f,ax=plt.subplots(figsize=(12,5.4));pos={'':(5,3),'1':(1.2,2),'2':(3.9,2),'3':(6,2),'4':(7.9,2),'5':(9.8,2),'12':(.4,1),'14':(2.2,1),'23':(3.9,1)};ed={'':11,'1':38,'2':37,'3':32,'4':39,'5':29,'12':40,'14':40,'23':31}
    dead={'3','4','5','12','14','23'}
    for k,(x,y) in pos.items():
        if k: X,Y=pos[k[:-1]];ax.plot([X,x],[Y-.0,y],color='#8a99a6',lw=1.6,zorder=1);ax.text((X+x)/2,(Y+y)/2+.03,'option '+k[-1],fontsize=10,ha='center',va='center',color=MUT,bbox=dict(fc='white',ec='none',pad=1.5),zorder=2)
        ax.text(x,y,('Root' if not k else 'Path '+k)+f'\nside {ed[k]}'+('\nall 6 blocked' if k in dead else ''),ha='center',va='center',fontsize=11,zorder=3,bbox=dict(boxstyle='round,pad=.45',fc='#ffe1e1' if k in dead else DEC,ec=RED if k in dead else '#2c6fa8',lw=1.4))
    ax.set_xlim(-.5,10.7);ax.set_ylim(.6,3.35);ax.axis('off');save(f,'14_tree')
def f_vec():
    f,ax=plt.subplots(figsize=(6,4.6));u=2+.6j;v=.7+1.5j
    arrow(ax,0j,u);arrow(ax,u,u+v,c='#2c6fa8');arrow(ax,0j,u+v,c=RED);txt(ax,u/2-.2j,'u',fontsize=15);txt(ax,u+v/2+.2,'v',fontsize=15);txt(ax,(u+v)/2-.35+.05j,'u + v',fontsize=14,color=RED);fin(ax,-.3,3.4,-.4,2.4);ax.set_title('Add steps head to tail',fontsize=13);save(f,'16_vectors')
def f_turn():
    f,ax=plt.subplots(figsize=(6,4.6));z=1.7*cmath.exp(1j*.35);w=z*Z[1]
    arrow(ax,0j,z);arrow(ax,0j,w,c=RED);ax.add_patch(Arc((0,0),1.6,1.6,theta1=math.degrees(.35),theta2=math.degrees(.35)+36,color=RED));txt(ax,z*1.1,'z',fontsize=15);txt(ax,w*1.12,'ζz',fontsize=15,color=RED);txt(ax,1.02*cmath.exp(1j*(.35+math.pi/10)),'36°',color=RED);ax.axhline(0,color='#c5d0d8',lw=.8,zorder=0);ax.axvline(0,color='#c5d0d8',lw=.8,zorder=0);fin(ax,-.4,2.2,-.3,2.0);ax.set_title('Multiplying by ζ turns an arrow by 36°',fontsize=13);save(f,'47_turn')
# ---- figures for the harder sections ----
SMALL=['11111', '112112', '1122113', '11141114', '11222114', '11231123', '12131213', '12221222', '111412115', '111421124', '112222115', '112231124', '112321133', '113131214', '113221223', '122221313']
UNF13=['1113431212415', '1113521221415', '1131243121244', '1131252122144', '1131341221253', '1131342121343', '1132125212135', '1132143121253', '1132152122153', '1212522131243', '1221252131225']
UV12={(4, 10): 2, (5, 8): 2, (6, 11): 19, (7, 14): 32, (8, 17): 22, (9, 15): 5, (9, 20): 7, (10, 18): 35, (10, 23): 4, (11, 21): 30, (11, 26): 2, (12, 19): 7, (12, 24): 15, (12, 29): 1, (13, 22): 30, (13, 27): 3, (14, 20): 1, (14, 25): 25, (14, 30): 1, (15, 23): 2, (15, 28): 16, (16, 26): 7, (16, 31): 4, (17, 29): 4, (17, 34): 1, (18, 27): 1, (18, 32): 1}

SOFT='#e9eef2'
def grid(f,ax): ax.axis('off')
def opt(e,a): return walk(BT if a<3 else BB,e[1],e[0],a%3)
def put(l,p):
    """side list after placing tile p: matched sides leave, the others join reversed"""
    l=list(l);un=[]
    for i in range(6):
        a,b=p[i],p[(i+1)%6];d=round(cmath.phase(b-a)/(math.pi/5))%10;m=[q for q in l if abs(q[0]-a)<1e-6 and q[1]==d]
        if m:l.remove(m[0])
        else:un.append((b,(d+5)%10))
    return l+un
def hits(R,tl,p):
    """pieces overlapped by tile p"""
    return [i for i,q in enumerate(R['D']+R['B']+[t for _,t in tl]) if P(p).intersection(P(q)).area>1e-6]
def f_anatomy():
    f,a=plt.subplots(2,3,figsize=(14,8.4));h=s/T
    for r in range(2):
        for k in range(3):
            ax=a[r][k];p=walk((BT,BB)[r],0,-.5+0j,k);col=(BOW,BOB)[r]
            keep=p
            if r==0:
                V=lambda i:p[(i-k)%6]
                keep=[V(0),V(1),V(2),V(5)] if k in(0,1) else [V(5),V(0),V(1),V(2)]
                if k==2: keep=[V(5),V(2),V(3),V(4)]
                assert any(abs(z+.5)<1e-9 for z in keep) and any(abs(z-.5)<1e-9 for z in keep)
            poly(ax,p,'#f4f4f4',ec='#9aa7b1',lw=1.1,ls='--');poly(ax,keep,col,lw=2,alpha=.85)
            ax.axhline(h,color=RED,lw=1.3,ls=(0,(5,3)));sl=P(keep).intersection(Polygon([(-9,h-1e-7),(9,h-1e-7),(9,h+1e-7),(-9,h+1e-7)])).bounds
            ax.plot([sl[0],sl[2]],[h,h],color=RED,lw=4.5,solid_capstyle='butt');ax.plot(0,h,'o',color='white',ms=10,mec=RED,mew=2.2)
            ax.plot([-.5,.5],[0,0],color=INK,lw=5)
            n=len(keep);i=next(i for i in range(n) if abs(keep[i]+.5)<1e-9 and abs(keep[(i+1)%n]-.5)<1e-9)
            for v,w,sg in((keep[i],keep[i-1],-1),(keep[(i+1)%n],keep[(i+2)%n],1)):
                hh=w.imag;nm='a' if abs(hh-h)<1e-9 else 's' if abs(hh-s)<1e-9 else 'τs' if abs(hh-T*s)<1e-9 else '?'
                assert nm!='?';x=w.real+sg*.16
                x=max(abs(x),.72)*sg
                ax.annotate('',xy=(x,hh),xytext=(x,0),arrowprops=dict(arrowstyle='<->',color=MUT,lw=1.2));ax.text(x+sg*.07,hh/2 if hh>h else hh/2-.02,nm,ha='left' if sg>0 else 'right',va='center',fontsize=14,color=INK,bbox=dict(fc='white',ec='none',pad=1))
            fin(ax,-1.75,1.75,-.75 if r==0 else -.15,2.05);ax.set_title(f"{('Bowtie','Bobbin')[r]}, position {k+1}\nslice from {sl[0]:.3f} to {sl[2]:.3f}".replace('-','−'),fontsize=11.5)
    save(f,'17_anatomy')
def f_heat():
    f,a=plt.subplots(1,2,figsize=(14.5,6.4),gridspec_kw=dict(width_ratios=[1.25,1]));ax=a[0];C=Rm['C'];n=14
    M=np.array([[abs(x-y) for y in C] for x in C]);d=(20-5*T)**.5
    from matplotlib.colors import LinearSegmentedColormap as LS
    im=ax.imshow(np.ma.masked_where(np.eye(n)>0,M),cmap=LS.from_list('b',['#1d5c91','#9cc6ea','#f3f8fc']),vmin=3.4,vmax=12)
    for i in range(n):
        for j in range(n):
            if i!=j: ax.text(j,i,f'{M[i,j]:.1f}',ha='center',va='center',fontsize=8.5,color='white' if M[i,j]<6 else INK)
    for i,j in((0,7),(7,0)): ax.add_patch(plt.Rectangle((j-.5,i-.5),1,1,fc='none',ec=RED,lw=3))
    ax.set_xticks(range(n));ax.set_yticks(range(n));ax.set_xlabel('decagon');ax.set_ylabel('decagon');ax.tick_params(length=0)
    for sp in ax.spines.values(): sp.set_visible(False)
    ax.set_title('Distances between all 14 centers',fontsize=13)
    ax=a[1];draw(ax,Rm,fs=10,hl=(0,7),vv=False)
    for i in range(n):
        for j in range(i):
            if (i-j)%n not in(1,n-1) and M[i,j]<6: ax.plot([C[i].real,C[j].real],[C[i].imag,C[j].imag],color=RED if (j,i)==(0,7) else '#2c6fa8',lw=3 if (j,i)==(0,7) else 1.3)
    ax.set_title('Non-neighbors closer than 6 units',fontsize=13);save(f,'18_distances')
def f_stretch():
    f,ax=plt.subplots(figsize=(14,5.6));k=2;j=[9,9]+[0]*(k+1)+[2,3]+[5]*(k+2);c=[0j]
    for x in j: c.append(c[-1]+Z[x])
    X=T+1+k
    for y,t in((-2*s,'lower row: height −2s'),(2*(T-1)*s,'upper row: height 2(τ − 1)s')): ax.axhline(y,color='#c5d0d8',lw=1.2,zorder=0);ax.text(-2.35,y+.06,t,fontsize=11.5,color=MUT)
    for x,y in zip(c,c[1:]): arrow(ax,x+.13*(y-x),y-.13*(y-x),c='#8397a8',lw=2)
    new=[2+1+i for i in range(k)]+[2+k+1+2+1+i for i in range(k)]
    for i,z in enumerate(c):
        pin=i in(0,len(c)-1);nw=i in new
        ax.add_patch(Circle((z.real,z.imag),.125,fc='#ffd9d9' if pin else BOW if nw else DEC,ec=RED if pin else INK,lw=1.4,zorder=3));txt(ax,z,str(i),fontsize=11,zorder=4)
    tip=c[2+k+1+1];ax.annotate(f'tip: height (τ − 2)s',xy=(tip.real+.13,tip.imag),xytext=(tip.real+.45,tip.imag),va='center',fontsize=11.5,arrowprops=dict(arrowstyle='-',color=MUT))
    ax.annotate('',xy=(c[2].real+.35,2*(T-1)*s-.05),xytext=(c[2].real+.35,-2*s+.05),arrowprops=dict(arrowstyle='<->',color=INK));ax.text(c[2].real+.42,-.45,'2τs ≈ 1.902',fontsize=12)
    ax.plot([c[0].real,c[-1].real],[c[0].imag,c[-1].imag],color=RED,lw=2.5,zorder=1);ax.annotate('the passage:\nd/L ≈ 0.954',xy=((c[0]+c[-1]).real/2,(c[0]+c[-1]).imag/2),xytext=(-1.25,.33),ha='center',va='center',color=RED,fontsize=12,arrowprops=dict(arrowstyle='-',color=RED))
    ax.annotate('',xy=(X,-1.42),xytext=(X-1,-1.42),arrowprops=dict(arrowstyle='<->',color=INK));ax.text(X-.5,-1.55,'one step = 1',ha='center',va='top',fontsize=11.5)
    fin(ax,-2.4,7.1,-1.8,1.05);save(f,'19_stretch')
def panel(ax,R,l,e,tl,name,dead,win):
    draw(ax,R,tiles=[],fs=9);
    for i,(nm,p) in enumerate(tl): poly(ax,p,BOW if nm=='T' else BOB,lw=1.4);txt(ax,cen(p),str(i+1),fontsize=11,weight='bold')
    z,d=l[e];w=z+Z[d];ax.plot([z.real,w.real],[z.imag,w.imag],color=RED,lw=5,solid_capstyle='round',zorder=5)
    for t in ax.texts: t.set_clip_on(True)
    fin(ax,*win);ax.set_title(name,fontsize=11.5,color=RED if dead else INK)
def run_cert(g,rows,shape,size,name,pad=2.6):
    """draw every node of a certificate, {path: side}; asserts that it is a proof"""
    R=ring(g);nodes=[]
    def go(path,l,tl):
        e=rows[path];r=[hits(R,tl,opt(l[e],a)) for a in range(6)];kids=[a for a in range(6) if not r[a]]
        nodes.append((path,l,e,tl,not kids))
        for a in kids: p=opt(l[e],a);go(path+str(a),put(l,p),tl+[('T' if a<3 else 'B',p)])
    go('',vlist(R),[]);assert len(nodes)==len(rows),(len(nodes),len(rows))
    pts=[z for nd in nodes for z in [nd[1][nd[2]][0]]+[q for _,t in nd[3] for q in t]]
    win=(min(z.real for z in pts)-pad,max(z.real for z in pts)+pad,min(z.imag for z in pts)-pad,max(z.imag for z in pts)+pad)
    f,a=plt.subplots(*shape,figsize=size)
    for ax in a.flat: ax.axis('off')
    for ax,(path,l,e,tl,dead) in zip(a.flat,nodes): panel(ax,R,l,e,tl,('Path '+path if path else 'Root')+f', side {e}'+(': all six blocked' if dead else ''),dead,win)
    f.tight_layout();save(f,name)
def f_cert9(): run_cert('121243121243',{'':11,'1':38,'2':37,'3':32,'4':39,'5':29,'12':40,'14':40,'23':31},(3,3),(13,13),'20_certificate')
def f_cert13(): run_cert('1113431212415',{'':8,'4':8,'40':30,'41':40,'413':27,'44':28},(2,3),(13,9),'21_certificate13')
def f_unf13():
    f,a=plt.subplots(3,4,figsize=(15,12.5))
    for ax in a.flat: ax.axis('off')
    for ax,g in zip(a.flat,UNF13): draw(ax,ring(g),label=False);ax.set_title(g,fontsize=12)
    f.tight_layout();save(f,'22_unfillable13')
def f_small():
    f,a=plt.subplots(4,4,figsize=(13,14))
    for ax,g in zip(a.flat,SMALL):
        R=ring(g);sol,_=fill(void(R),vlist(R));assert sol;u=sum(x[0]=='T' for x in sol);draw(ax,R,label=False,tiles=sol,vv=False);ax.set_title(f'{g}\n{u} + {len(sol)-u} tiles',fontsize=11.5)
    f.tight_layout();save(f,'23_small_rings')
def f_uv():
    f,ax=plt.subplots(figsize=(10,6.4));bad={(11,16):'121243121243',(10,18):'121252122143',(9,20):'122125122125'}
    for (u,v),m in UV12.items(): ax.scatter(u,v,s=26*m+40,color='#9cc6ea',ec='#2c6fa8',lw=1,zorder=2);ax.text(u,v,str(m),ha='center',va='center',fontsize=9,zorder=5)
    for (u,v),g in bad.items():
        ax.scatter(u,v,s=26*UV12.get((u,v),0)+170,fc='none',ec=RED,lw=2.4,zorder=4);ax.annotate(g,xy=(u,v),xytext=(u+4.3,v-4.4),color=RED,fontsize=11,va='center',arrowprops=dict(arrowstyle='-',color=RED,lw=1,shrinkB=9))
    ax.set_xlabel('bowties needed, u');ax.set_ylabel('bobbins needed, v');ax.grid(color=SOFT,zorder=0);ax.set_axisbelow(True)
    for k in('top','right'): ax.spines[k].set_visible(False)
    ax.set_xlim(3,20);ax.set_ylim(6,36);save(f,'24_tile_counts')
def f_cancel():
    R=ring('11111');sol,_=fill(void(R),vlist(R));f,a=plt.subplots(1,3,figsize=(15,5.2));cs=[cen(p) for _,p in sol]
    for ax,gap,t in zip(a,(.22,.09,0),('Each outline runs counterclockwise','Inner sides meet in opposite directions','They cancel; only the void\'s outline is left')):
        if gap:
            for (nm,p),c in zip(sol,cs):
                q=[z*(1+gap)-0*c+0 if 0 else z+c*0 for z in p];m=sum(cs)/len(cs);sh=(c-m)*(gap*3 if gap>.1 else 0);q=[c+(z-c)*(1-(.06 if gap>.1 else .12))+sh for z in p]
                poly(ax,q,BOW if nm=='T' else BOB,ec='none',alpha=.45)
                for i in range(6): x,y=q[i],q[(i+1)%6];arrow(ax,x,y,lw=1.6,ms=12)
        else:
            for nm,p in sol: poly(ax,p,'#f3f8f3',ec='#c9d3da',lw=1,ls='--')
            for z,d in vlist(R): arrow(ax,z,z+Z[d],c=RED,lw=2.4,ms=15)
        m=sum(cs)/len(cs);fin(ax,m.real-2.5,m.real+2.5,m.imag-2.5,m.imag+2.5);ax.set_title(t,fontsize=12.5)
    save(f,'25_cancel')
def f_blocked14():
    f,a=plt.subplots(1,3,figsize=(15.5,5.8))
    for ax,g in zip(a,('12123431212343','12123521221343','12212531221253')):
        R=ring(g);l=vlist(R);bl=[e for e in l if all(hits(R,[],opt(e,k)) for k in range(6))];assert len(bl)==2,len(bl);draw(ax,R,label=False)
        for z,d in bl: w=z+Z[d];ax.plot([z.real,w.real],[z.imag,w.imag],color=RED,lw=5)
        ax.set_title(g,fontsize=12.5)
    save(f,'26_blocked14')

# ---- figures for the foundation chapters ----
BLUE='#2c6fa8';GRN='#1c8a3c';PALE='#c5d0d8'
def reg(n,r=1,rot=0,c=0j): return [c+r*cmath.exp(1j*(2*math.pi*k/n+rot)) for k in range(n)]
def seg(ax,a,b,**k): ax.plot([a.real,b.real],[a.imag,b.imag],**k)
def dot(ax,z,c=INK,ms=7,**k): ax.plot(z.real,z.imag,'o',color=c,ms=ms,**k)
def axes(ax): ax.axhline(0,color=PALE,lw=1,zorder=0);ax.axvline(0,color=PALE,lw=1,zorder=0)
def f_turning():
    f,a=plt.subplots(1,2,figsize=(13,5));ax=a[0];p=[0j,3+0j,3.9+1.6j,2+2.9j,-.4+1.9j];poly(ax,p,DEC,lw=1.6)
    for z in(p[2],p[3]): seg(ax,p[0],z,color=MUT,ls='--',lw=1.3)
    for i in range(1,4): txt(ax,sum((p[0],p[i],p[i+1]))/3,'180°',fontsize=13)
    fin(ax,-.7,4.4,-.4,3.2);ax.set_title('5 sides, 3 triangles: angle sum 3 × 180° = 540°',fontsize=13)
    ax=a[1];poly(ax,p,'#eef4fa',lw=1.6);n=5
    for i in range(n):
        v=p[i];u=(v-p[i-1])/abs(v-p[i-1]);w=(p[(i+1)%n]-v)/abs(p[(i+1)%n]-v);seg(ax,v,v+.85*u,color=MUT,ls='--');t0=math.degrees(cmath.phase(u));t=math.degrees(cmath.phase(w/u))
        ax.add_patch(Arc((v.real,v.imag),1,1,theta1=t0,theta2=t0+t,color=RED,lw=2));txt(ax,v+.78*cmath.exp(1j*math.radians(t0+t/2)),f'{t:.0f}°',color=RED,fontsize=11)
    fin(ax,-1.4,5,-.7,3.8);ax.set_title('Walking once around: the red turns add to 360°',fontsize=13);save(f,'27_turning')
def f_convex():
    f,a=plt.subplots(1,2,figsize=(9.6,4.4));ax=a[0];p=walk(BB);poly(ax,p,BOB);u,v=.1+.3j+0j,.9+1.6j;c=cen(p);u,v=c-.7+.1j,c+.45+.3j;seg(ax,u,v,color=INK,lw=2);dot(ax,u);dot(ax,v);fin(ax,-1.2,2.1,-.2,1.6);ax.set_title('Convex: every segment stays inside',fontsize=12)
    ax=a[1];p=walk(BT);poly(ax,p,BOW);u,v=.12+.1j,.12+1.8j;seg(ax,u,v,color=RED,lw=2);dot(ax,u);dot(ax,v);fin(ax,-1,2,-.15,2.05);ax.set_title('Not convex: this segment leaves',fontsize=12);save(f,'28_convex')
def f_separate():
    f,ax=plt.subplots(figsize=(6,4));q=[T*z*cmath.rect(1,math.pi/10)-1.15 for z in Z];poly(ax,q,DEC);r=[z*.8+cmath.rect(1.4,0) -.75-.2j for z in walk(BB,1)];
    e=max(z.real for z in q);seg(ax,e-1j/2,e+1j/2,color=INK,lw=3.5);r=[z*1 for z in walk(BB,2)];sh=e+.3-min(z.real for z in r);r=[z+sh-.6j for z in r];poly(ax,r,BOB);ax.plot([e,e],[-1.9,1.9],color=RED,lw=2,ls='--');fin(ax,-2.9,3.1,-1.95,1.95);ax.set_title('A separating line: no overlap',fontsize=12);save(f,'51_separate')
def f_regular():
    f,a=plt.subplots(1,3,figsize=(14,4.7));cols=(DEC,BOW,BOB)
    for ax,n in zip(a,(3,4,6)):
        w=2.6
        if n==4:
            for i in range(-3,4):
                for j in range(-3,4): poly(ax,[i+j*1j,i+1+j*1j,i+1+(j+1)*1j,i+(j+1)*1j],cols[(i+j)%2])
            m=4
        else:
            h=cmath.exp(1j*math.pi/3)
            if n==3:
                for i in range(-6,7):
                    for j in range(-4,5): o=i+j*h;poly(ax,[o,o+1,o+h],cols[0]);poly(ax,[o+1,o+1+h,o+h],cols[1])
                m=6
            else:
                for i in range(-4,5):
                    for j in range(-4,5): o=(1+h)*i+(h*(1+h))*j;poly(ax,[o+z-1 for z in reg(6)],cols[(i-j)%3])
                m=3
        dot(ax,0j,RED,10);fin(ax,-w,w,-1.9,1.9);an=180-360//n;ax.set_title(f'{m} × {an}° = 360°',fontsize=14)
        for t in ax.patches: t.set_clip_on(True)
    save(f,'29_regular_tilings')
def f_rect():
    f,a=plt.subplots(1,2,figsize=(13.5,5));ax=a[0];x0,y0,x1,y1=0,0,13,8;F=[8,5,3,2,1,1];cc=['#cfe4f7','#f9cf8f','#a9ded5','#dfe7ee','#f3b0b0','#e3f5e3']
    for i,q in enumerate(F):
        d=i%4
        if d==0:s0=(x0,y0);x0+=q;ctr=(x0,y0);th=(90,180)
        elif d==1:s0=(x0,y1-q);y1-=q;ctr=(x0,y1);th=(0,90)
        elif d==2:s0=(x1-q,y0 if 0 else y1-q);x1-=q;ctr=(x1,y1);th=(270,360)
        else:s0=(x0,y0);y0+=q;ctr=(x1,y0);th=(180,270)
        ax.add_patch(plt.Rectangle(s0,q,q,fc=cc[i],ec=INK,lw=1.2));ax.text(s0[0]+q/2,s0[1]+q/2,str(q),ha='center',va='center',fontsize=9+q*1.6)
    fin(ax,-.2,13.2,-.2,8.2);ax.set_title('Squares with Fibonacci sides: 13 / 8 = 1.625',fontsize=13)
    ax=a[1];F=[1,1]
    while len(F)<12: F.append(F[-1]+F[-2])
    r=[F[i+1]/F[i] for i in range(9)];ax.axhline(T,color=RED,lw=1.6);ax.plot(range(1,10),r,'-o',color=BLUE,lw=2,ms=7);ax.text(9.2,T+.03,'τ ≈ 1.618',color=RED,ha='right',fontsize=12)
    for i in range(5): ax.text(i+1.12,r[i]+(.055 if i%2 else -.07),f'{F[i+1]}/{F[i]}',fontsize=11)
    ax.set_ylim(.85,2.15);ax.set_xticks(range(1,10));ax.set_xlabel('position in the sequence')
    for k in('top','right'): ax.spines[k].set_visible(False)
    ax.set_title('Ratios of neighbors close in on τ',fontsize=13);save(f,'30_fibonacci')
def f_pent():
    f,a=plt.subplots(1,2,figsize=(12,5.4));ax=a[0];p=reg(5,1,math.pi/2);poly(ax,p,'#eef4fa',lw=2)
    for i in range(5): seg(ax,p[i],p[(i+2)%5],color=BLUE,lw=1.5)
    seg(ax,p[2],p[3],color=INK,lw=4);seg(ax,p[1],p[4],color=RED,lw=4);txt(ax,(p[2]+p[3])/2-.12j,'side 1',fontsize=13);txt(ax,(p[1]+p[4])/2+.13j,'diagonal τ',color=RED,fontsize=13,bbox=dict(fc='white',ec='none',pad=1));fin(ax,-1.2,1.2,-1.1,1.15);ax.set_title('In a regular pentagon, diagonal : side = τ',fontsize=13)
    ax=a[1];q=reg(5,1,math.pi/2)
    for k in range(4):
        poly(ax,q,('#cfe4f7','#f9cf8f','#a9ded5','#f3b0b0')[k],lw=1.3)
        for i in range(5): seg(ax,q[i],q[(i+2)%5],color=INK,lw=1)
        q=reg(5,abs(q[0])/T**2,-cmath.phase(q[0]) if 0 else cmath.phase(q[0])+math.pi)
    fin(ax,-1.2,1.2,-1.1,1.15);ax.set_title('The diagonals make a smaller pentagon, forever',fontsize=13);save(f,'31_pentagon')
def f_cross():
    f,a=plt.subplots(1,2,figsize=(11,4.6));u,v=3+.6j,1.1+2j;ax=a[0];pr=(v*u.conjugate()).real/abs(u)**2*u
    arrow(ax,0j,u);arrow(ax,0j,v,c=BLUE);seg(ax,v,pr,color=MUT,ls='--');seg(ax,0j,pr,color=RED,lw=4,alpha=.7);txt(ax,u+.18,'u',fontsize=15);txt(ax,v+.18j,'v',fontsize=15);txt(ax,.45+.38j,'θ',fontsize=13);txt(ax,pr/2-.27j,'|v| cos θ',color=RED,fontsize=12);fin(ax,-.4,3.6,-.6,2.6);ax.set_title('Dot product: u · v = |u||v| cos θ',fontsize=13)
    ax=a[1];poly(ax,[0j,u,u+v,v],'#fdebcb',ec=MUT,lw=1);arrow(ax,0j,u);arrow(ax,0j,v,c=BLUE);txt(ax,(u+v)/2,'area = u × v',fontsize=13);txt(ax,u+.18,'u',fontsize=15);txt(ax,v+.18j,'v',fontsize=15);fin(ax,-.4,4.4,-.4,3);ax.set_title('Cross product: signed area',fontsize=13);save(f,'32_dot_cross')
def f_shoelace():
    f,a=plt.subplots(1,3,figsize=(15,4.6));p=[2+1j,5+2j,4+4j,1+3j]
    def tri(ax,i,c,e,t,z): poly(ax,[0j,p[i],p[(i+1)%4]],c,ec=e,lw=1.6,alpha=.8);txt(ax,z,t,color=e,fontsize=14,weight='bold')
    tri(a[0],1,'#d3efda',GRN,'+6',3.1+2.35j);tri(a[0],2,'#d3efda',GRN,'+4',1.75+2.5j);a[0].set_title('Add: 6 + 4 = 10',fontsize=14)
    tri(a[1],0,'#f8d0d0',RED,'−0.5',4.15+1.0j);tri(a[1],3,'#f8d0d0',RED,'−2.5',1.0+1.45j);a[1].set_title('Take away: 0.5 + 2.5 = 3',fontsize=14)
    poly(a[2],p,DEC,ec='none');txt(a[2],3+2.5j,'7',fontsize=20,weight='bold');a[2].set_title('Left over: 10 − 3 = 7',fontsize=14)
    for ax in a:
        poly(ax,p,'none',lw=2.2);dot(ax,0j);txt(ax,-.2-.25j,'O',fontsize=13)
        for z,t,o in zip(p,('(2, 1)','(5, 2)','(4, 4)','(1, 3)'),(.4-.5j,.2-.35j,.1+.3j,-.35+.3j)): dot(ax,z,ms=5);txt(ax,z+o,t,fontsize=11,color=MUT)
        fin(ax,-.6,5.7,-.6,4.6)
    save(f,'48_shoelace')
def f_cplane():
    f,a=plt.subplots(1,2,figsize=(11,5));z=2+1.5j;ax=a[0];axes(ax);arrow(ax,0j,z);seg(ax,2+0j,z,color=MUT,ls='--');seg(ax,1.5j,z,color=MUT,ls='--');dot(ax,z);dot(ax,z.conjugate(),RED);arrow(ax,0j,z.conjugate(),c=RED);txt(ax,z+.45+.12j,'z = x + iy',fontsize=13);txt(ax,z.conjugate()+.45-.15j,'z̄ = x − iy',fontsize=13,color=RED);txt(ax,.8+.95j,'|z|',fontsize=13);txt(ax,2.15-.2j,'x',fontsize=13);txt(ax,-.2+1.5j,'iy',fontsize=13);ax.add_patch(Arc((0,0),1.2,1.2,theta1=0,theta2=math.degrees(cmath.phase(z)),color=BLUE,lw=2));txt(ax,.85+.25j,'θ',color=BLUE,fontsize=14);fin(ax,-.7,3.4,-2,2.1);ax.set_title('Modulus, angle and conjugate',fontsize=13)
    ax=a[1];axes(ax);z=1.5*cmath.exp(1j*.45);w=1.3*cmath.exp(1j*.95);poly(ax,[0j,1+0j,z],'#cfe4f7',ec=BLUE,alpha=.7);poly(ax,[0j,w,z*w],'#f9cf8f',ec=RED,alpha=.7)
    for q,t in((1+0j,'1'),(z,'z'),(w,'w'),(z*w,'zw')): dot(ax,q);txt(ax,q+.17*q/abs(q)+(.05-.1j if t=='1' else 0),t,fontsize=15)
    fin(ax,-.7,2,-.35,2.2);ax.set_title('Multiplying by w: turn and stretch',fontsize=13);save(f,'33_complex_plane')
def f_powers():
    f,ax=plt.subplots(figsize=(6.4,6));axes(ax);r=1.12*cmath.exp(1j*math.pi/5);ax.add_patch(Circle((0,0),1,fc='none',ec=PALE,ls='--'));ps=[r**k for k in range(12)]
    for x,y in zip(ps,ps[1:]): seg(ax,x,y,color=BLUE,lw=1.5)
    for k,q in enumerate(ps): dot(ax,q,RED if k%10==0 else INK,6);txt(ax,q*(1+.2/abs(q)),'1' if k==0 else 'z' if k==1 else f'z{str(k).translate(str.maketrans("0123456789","⁰¹²³⁴⁵⁶⁷⁸⁹"))}',fontsize=11)
    fin(ax,-2.9,3.6,-2.9,3.1);ax.set_title('Powers of z, for |z| = 1.12 and angle 36°',fontsize=13);save(f,'50_powers')
def f_roots():
    f,a=plt.subplots(1,4,figsize=(16,4.4))
    for ax,n in zip(a,(3,4,5,10)):
        ax.add_patch(Circle((0,0),1,fc='none',ec=PALE,ls='--'));axes(ax);p=reg(n);poly(ax,p,DEC,ec=BLUE,lw=1.6,alpha=.7)
        lab={3:['1','ω','ω²'],4:['1','i','−1','−i']}.get(n)
        for k,z in enumerate(p): dot(ax,z,RED if math.gcd(k,n)==1 else INK,8);txt(ax,z*1.2,lab[k] if lab else str(k),fontsize=13)
        fin(ax,-1.4,1.4,-1.35,1.35);ax.set_title(f'n = {n}',fontsize=14)
    save(f,'34_roots')
def f_vanish():
    f,a=plt.subplots(1,4,figsize=(16,4.2))
    for ax,w,t in zip(a,([0,5],[0,2,4,6,8],[1,3,5,7,9],[0,3,4,5,8,9]),('opposite pair','five even digits','five odd digits','three pairs: the bobbin')):
        p=[0j]
        for d in w:p.append(p[-1]+Z[d])
        if len(w)==2: arrow(ax,0j-.0j,1+0j,c=BLUE,lw=2.5);arrow(ax,1-.12j,-.12j,c=RED,lw=2.5);txt(ax,.5+.13j,'0',fontsize=14);txt(ax,.5-.27j,'5',fontsize=14);fin(ax,-.4,1.4,-.9,.8)
        else:
            for x,y,d in zip(p,p[1:],w): arrow(ax,x,y,c=BLUE,lw=2.5);txt(ax,(x+y)/2+(y-x)*-1j*.17,str(d),fontsize=14)
            xs=[z.real for z in p];ys=[z.imag for z in p];fin(ax,min(xs)-.35,max(xs)+.35,min(ys)-.3,max(ys)+.3)
        ax.set_title(t,fontsize=13)
    save(f,'35_vanishing')
def dial(ax,n,hl={},r=1,lab=True):
    ax.add_patch(Circle((0,0),r,fc='#f7fafc',ec=PALE,lw=1.4))
    for k,z in enumerate(reg(n)): ax.add_patch(Circle((z.real,z.imag),.13,fc=hl.get(k,DEC),ec=INK,lw=1.2,zorder=4));txt(ax,z,str(k),fontsize=12,zorder=5)
    fin(ax,-1.45,1.45,-1.3,1.3)
def f_clock():
    f,ax=plt.subplots(figsize=(5,4.8));dial(ax,10,{7:BOW,2:BOB})
    for k in range(7,12): x=1.28*cmath.exp(1j*math.pi*k/5);y=1.28*cmath.exp(1j*math.pi*(k+1)/5);arrow(ax,x,y,c=RED,lw=1.6,ms=11)
    ax.set_title('7 + 5 ≡ 2 (mod 10)',fontsize=14);save(f,'36_clock')
def f_subgroups():
    f,a=plt.subplots(1,2,figsize=(10,4.8));z=reg(10);ax=a[0];dial(ax,10,{0:BOW,5:BOW});seg(ax,z[0],z[5],color=RED,lw=2.5);ax.set_title('Subgroup {0, 5}: opposite directions',fontsize=13)
    ax=a[1];e=[z[2*k] for k in range(5)];poly(ax,e,'#d9efec',ec=GRN,lw=2.2);dial(ax,10,{k:BOB for k in(0,2,4,6,8)});ax.patches[0].set_zorder(1);ax.patches[1].set_zorder(0);ax.set_title('Subgroup {0, 2, 4, 6, 8}: a pentagon',fontsize=13);save(f,'49_subgroups')
def f_cayley():
    f,a=plt.subplots(1,2,figsize=(12.5,5.8));cm=plt.get_cmap('twilight_shifted')
    for ax,op,t in zip(a,(lambda x,y:(x+y)%10,lambda x,y:x*y%10),('Addition mod 10: a group','Multiplication mod 10: not a group')):
        for x in range(10):
            for y in range(10):
                v=op(x,y);col='#ffd9d9' if v==0 and t[0]=='M' else plt.get_cmap('Blues')(.08+.055*v);ax.add_patch(plt.Rectangle((x,9-y),1,1,fc=col,ec='white'));ax.text(x+.5,9.5-y,str(v),ha='center',va='center',fontsize=12)
        for x in range(10): ax.text(x+.5,10.35,str(x),ha='center',va='center',weight='bold',color=RED);ax.text(-.4,9.5-x,str(x),ha='center',va='center',weight='bold',color=RED)
        ax.set_xlim(-.8,10.1);ax.set_ylim(-.1,10.8);ax.set_aspect('equal');ax.axis('off');ax.set_title(t,fontsize=13)
    save(f,'37_cayley')
def f_dihedral():
    f,a=plt.subplots(2,5,figsize=(15,6.4));p=reg(5,1,math.pi/2)
    for k in range(5):
        for r in range(2):
            ax=a[r][k];poly(ax,p,DEC if r==0 else '#fdebcb',lw=1.5);g=lambda i:(i+k)%5 if r==0 else (k-i)%5
            if r: z=cmath.exp(1j*math.pi*k/5)*1j;seg(ax,-1.25*z,1.25*z,color=RED,ls='--',lw=1.6)
            for i in range(5): txt(ax,p[g(i)]*.78,'ABCDE'[i],fontsize=14,weight='bold')
            fin(ax,-1.3,1.3,-1.25,1.3);ax.set_title(f'turn by {72*k}°' if r==0 else 'reflection',fontsize=12.5)
    save(f,'38_dihedral')
def f_lattices():
    f,a=plt.subplots(1,3,figsize=(15,5.2));w=cmath.exp(2j*math.pi/3)
    for ax,b,t in((a[0],1j,'Gaussian integers ℤ[i]: a square grid'),(a[1],w,'Eisenstein integers ℤ[ω]: triangles')):
        axes(ax)
        for i in range(-7,8):
            for j in range(-5,6):
                z=i+j*b
                if abs(z.real)<3.3 and abs(z.imag)<3.3: dot(ax,z,BLUE,6)
        n=4 if b==1j else 6
        for z in reg(n): dot(ax,z,RED,9)
        dot(ax,0j,INK,8);fin(ax,-3.3,3.3,-3.3,3.3);ax.set_title(t,fontsize=13)
    ax=a[2];axes(ax);import itertools
    P3=[sum(c*Z[k] for k,c in enumerate(q)) for q in itertools.product(range(-3,4),repeat=4)];P3=[z for z in P3 if abs(z.real)<3.3 and abs(z.imag)<3.3]
    ax.plot([z.real for z in P3],[z.imag for z in P3],'o',color=BLUE,ms=2.4,alpha=.75)
    for z in Z: dot(ax,z,RED,9)
    dot(ax,0j,INK,8);fin(ax,-3.3,3.3,-3.3,3.3);ax.set_title('ℤ[ζ]: points crowd everywhere',fontsize=12.5);save(f,'39_lattices')
def f_ztau():
    f,ax=plt.subplots(figsize=(10,6));T2=1-T
    for p in range(-12,13):
        for q in range(-9,10):
            x,y=p+q*T,p+q*T2
            if abs(x)<5.2 and abs(y)<5.2: ax.plot(x,y,'o',color=BLUE,ms=5,zorder=2);ax.plot([x,x],[-5.6,-5.45],color=MUT,lw=1)
    ax.axhline(0,color=PALE,zorder=0);ax.axvline(0,color=PALE,zorder=0)
    for p,q,t in((0,0,'0'),(1,0,'1'),(0,1,'τ'),(-1,1,'τ − 1'),(1,1,'τ + 1'),(2,-1,'2 − τ')):
        x,y=p+q*T,p+q*T2;ax.plot(x,y,'o',color=RED,ms=8,zorder=3);ax.text(x+.13,y+.18,t,color=RED,fontsize=13)
    ax.set_xlim(-5.3,5.3);ax.set_ylim(-5.7,5.3);ax.set_aspect('equal');ax.set_xlabel('the number  p + qτ');ax.set_ylabel('its conjugate  p + q(1 − τ)')
    for k in('top','right'): ax.spines[k].set_visible(False)
    save(f,'40_golden_integers')
def f_chess():
    f,a=plt.subplots(1,2,figsize=(12.5,5.6))
    for ax,t in zip(a,('62 squares, but 30 dark and 32 light','One domino always covers one of each')):
        for i in range(8):
            for j in range(8):
                if (i,j) in((0,0),(7,7)): continue
                ax.add_patch(plt.Rectangle((i,j),1,1,fc='#8fb3d1' if (i+j)%2==0 else '#f3f8fc',ec=MUT,lw=.7))
        ax.set_title(t,fontsize=13);ax.set_xlim(-.1,8.1);ax.set_ylim(-.1,8.1);ax.set_aspect('equal');ax.axis('off')
    for x,y,h in((1,0,1),(3,0,1),(5,0,1),(0,1,0),(1,1,1),(3,1,0),(4,1,1),(6,1,0),(7,0,0),(1,2,0),(2,2,0),(4,2,1),(0,3,0)): a[1].add_patch(plt.Rectangle((x+.08,y+.08),(2 if h else 1)-.16,(1 if h else 2)-.16,fc=BOW,ec=INK,alpha=.8,lw=1.2))
    save(f,'41_chessboard')
def f_tromino():
    f,a=plt.subplots(1,3,figsize=(14.5,5));col=[DEC,BOW,BOB,'#f3b0b0','#dfe7ee']
    def lt(ax,cells,c):
        from shapely.ops import unary_union as uu
        from shapely.geometry import box
        g=uu([box(x,y,x+1,y+1) for x,y in cells]);ax.add_patch(MP(list(g.exterior.coords),fc=c,ec=INK,lw=1.6,zorder=3))
    def solve(x,y,n,h,out):
        if n==1: return
        m=n//2;mid=[(x+m-1,y+m-1),(x+m,y+m-1),(x+m-1,y+m),(x+m,y+m)];qs=[(x,y),(x+m,y),(x,y+m),(x+m,y+m)]
        k=next(i for i,(u,v) in enumerate(qs) if u<=h[0]<u+m and v<=h[1]<v+m);out.append([c for i,c in enumerate(mid) if i!=k])
        for i,(u,v) in enumerate(qs): solve(u,v,m,h if i==k else mid[i],out)
    for ax,n,h,t in zip(a,(2,8,8),((1,1),(5,6),(5,6)),('Base case: 2 × 2','Step: one tile in the middle','The finished 8 × 8 board')):
        o=[];solve(0,0,n,h,o);ax.add_patch(plt.Rectangle((0,0),n,n,fc='#f7fafc',ec=INK,lw=1.4))
        for i in range(n+1): ax.plot([0,n],[i,i],color=PALE,lw=.8);ax.plot([i,i],[0,n],color=PALE,lw=.8)
        for i,c in enumerate(o if t[0]!='S' else o[:1]): lt(ax,c,col[(c[0][0]*3+c[0][1]*5+i)%5] if n>2 else BOW)
        if t[0]=='S': ax.plot([4,4],[0,8],color=RED,lw=2,ls='--');ax.plot([0,8],[4,4],color=RED,lw=2,ls='--')
        ax.add_patch(plt.Rectangle(h,1,1,fc=INK,zorder=4));ax.set_xlim(-.1,n+.1);ax.set_ylim(-.1,n+.1);ax.set_aspect('equal');ax.axis('off');ax.set_title(t,fontsize=13)
    save(f,'42_tromino')
def f_queens():
    n=4;nodes=[];
    def go(q,x0,x1,dep,par):
        i=len(nodes);nodes.append(((x0+x1)/2,-dep,q,par));k=[c for c in range(n) if all(c!=d and abs(c-d)!=len(q)-j for j,d in enumerate(q))]
        if len(q)<n:
            for j,c in enumerate(k): go(q+[c],x0+(x1-x0)*j/len(k),x0+(x1-x0)*(j+1)/len(k),dep+1,i)
    go([],0,16,0,None);f,ax=plt.subplots(figsize=(14,8));leaf={i for i in range(len(nodes))}-{x[3] for x in nodes}
    for i,(x,y,q,p) in enumerate(nodes):
        if p is not None: ax.plot([nodes[p][0],x],[nodes[p][1]*1.75-.55,y*1.75+.55],color=MUT,lw=1.3,zorder=0)
        ok=len(q)==n;e=GRN if ok else RED if i in leaf else INK
        for r in range(n):
            for c in range(n): ax.add_patch(plt.Rectangle((x-.55+c*.275,y*1.75+.275-r*.275),.275,.275,fc='#dbe7f0' if (r+c)%2 else 'white',ec=PALE,lw=.4))
        ax.add_patch(plt.Rectangle((x-.55,y*1.75-.55),1.1,1.1,fc='none',ec=e,lw=2.4 if e!=INK else 1.2))
        for r,c in enumerate(q): ax.plot(x-.55+(c+.5)*.275,y*1.75+.4125-r*.275,'o',color=e,ms=6.5)
    ax.set_xlim(-.2,16.2);ax.set_ylim(-7.7,.7);ax.set_aspect('equal');ax.axis('off');save(f,'43_queens');return len(nodes)
def f_penrose():
    f,a=plt.subplots(1,2,figsize=(13.5,6));ax=a[0];tr=[(0,0j,cmath.rect(1,(2*i-1)*math.pi/10),cmath.rect(1,(2*i+1)*math.pi/10)) for i in range(10)];tr=[(c,A,C,B) if i%2 else (c,A,B,C) for i,(c,A,B,C) in enumerate(tr)]
    for _ in range(5):
        o=[]
        for c,A,B,C in tr:
            if c==0: q=A+(B-A)/T;o+=[(0,C,q,B),(1,q,C,A)]
            else: q=B+(A-B)/T;r=B+(C-B)/T;o+=[(1,r,C,A),(1,q,r,B),(0,r,q,A)]
        tr=o
    for c,A,B,C in tr: poly(ax,[A,B,C],BOW if c==0 else '#9cc6ea',ec=BOW if c==0 else '#9cc6ea',lw=.3);ax.plot([C.real,A.real,B.real],[C.imag,A.imag,B.imag],color=INK,lw=.7)
    fin(ax,-1,1,-1,1);ax.set_title('Penrose rhombs: five-fold, and never periodic',fontsize=13)
    ax=a[1];sh=[('decagon',[0,1,2,3,4,5,6,7,8,9],DEC),('pentagon',[0,2,4,6,8],'#dfe7ee'),('rhombus',[0,2,5,7],'#f3b0b0'),('bobbin',BB,BOB),('bowtie',BT,BOW)];pos=[0j,3.9+.4j,6.0+.5j,.3-2.3j,4.1-2.6j]
    for (nm,w,c),o in zip(sh,pos):
        p=[o]
        for d in w[:-1]:p.append(p[-1]+Z[d])
        assert abs(p[-1]+Z[w[-1]]-p[0])<1e-9;poly(ax,p,c,lw=1.6);m=min(z.imag for z in p);txt(ax,cen(p).real+1j*(m-.25),nm,fontsize=13)
    fin(ax,-1.4,7.6,-3.1,3.3);ax.set_title('The five girih tiles, all with side 1',fontsize=13);save(f,'44_penrose_girih')
def f_orbit():
    f,a=plt.subplots(1,3,figsize=(14.5,5));w=(1,1,2,1,1,2);R=ring('112112')
    for ax,k,rv,t in zip(a,(0,1,0),(0,0,1),('start at A, counterclockwise: 112112','start at B, counterclockwise: 121121','start at A, clockwise: 121121')):
        draw(ax,R,label=False)
        g=gaps(R['j']);st=0 if k==0 else 1
        for i,c in enumerate(R['C']): txt(ax,c,str(g[i]),fontsize=17,weight='bold' if i==st else 'normal',color=RED if i==st else INK)
        m=sum(R['C'])/6;ax.set_title(t,fontsize=12.5);c=R['C'][st];d=(R['C'][(st+(-1 if rv else 1))%6]-c);n=(c-m)/abs(c-m);arrow(ax,c+n*1.95,c+n*1.95+d*.45,c=RED,lw=2.4);x=ax.get_xlim();y=ax.get_ylim();fin(ax,x[0]-.5,x[1]+.5,y[0]-.7,y[1]+.5)
    save(f,'45_reading_codes')
def f_tile_areas():
    f,a=plt.subplots(1,3,figsize=(14,4.7),gridspec_kw=dict(width_ratios=[1,1.35,1.5]));w=T*s
    def height(ax,x,y0,y1,t): ax.annotate('',xy=(x,y1),xytext=(x,y0),arrowprops=dict(arrowstyle='<->',color=BLUE,lw=1.4,shrinkA=0,shrinkB=0));txt(ax,x+.2+1j*(y0+y1)/2,t,color=BLUE,fontsize=15)
    ax=a[0];p=walk(BT);poly(ax,p,BOW,lw=2);seg(ax,p[5],p[2],color=RED,ls='--',lw=2)
    for z in(p[0]+.21+.15j,p[1]-.21+.15j,p[3]-.21-.15j,p[4]+.21-.15j): txt(ax,z,'72°',fontsize=12)
    txt(ax,p[5]-.32,'216°',fontsize=12);txt(ax,.5-.15j,'1',fontsize=14);txt(ax,.5+1j*(2*w+.15),'1',fontsize=14);txt(ax,1.0+1j*(w+.12),'2 − τ',color=RED,fontsize=13);seg(ax,1+0j,1.5+0j,color=PALE,lw=1);seg(ax,p[2],1.5+1j*w,color=PALE,lw=1);seg(ax,1+2j*w,1.5+2j*w,color=PALE,lw=1)
    height(ax,1.35,0,w,'τs');height(ax,1.35,w,2*w,'τs');fin(ax,-.35,1.8,-.3,2.15);ax.set_title('Bowtie: area (2τ − 1)s ≈ 1.314',fontsize=13)
    ax=a[1];p=walk(BB,6,-.5+1j*s);poly(ax,p,BOB,lw=2);seg(ax,p[1],p[4],color=RED,ls='--',lw=2)
    txt(ax,p[1]+.52+.13j,'72°',fontsize=12);txt(ax,p[4]-.52-.13j,'72°',fontsize=12)
    for z in(p[2]+.16+.14j,p[3]-.16+.14j,p[0]+.16-.14j,p[5]-.16-.14j): txt(ax,z,'144°',fontsize=12)
    txt(ax,-1j*(s+.15),'1',fontsize=14);txt(ax,1j*(s+.15),'1',fontsize=14);txt(ax,.0+.12j,'1 + τ',color=RED,fontsize=13);seg(ax,.5-1j*s,1.75-1j*s,color=PALE,lw=1);seg(ax,p[4],1.75+0j,color=PALE,lw=1);seg(ax,.5+1j*s,1.75+1j*s,color=PALE,lw=1)
    height(ax,1.6,-s,0,'s');height(ax,1.6,0,s,'s');fin(ax,-1.45,2,-1.05,1.05);ax.set_title('Bobbin: area (τ + 2)s ≈ 2.127',fontsize=13)
    ax=a[2]
    for o,k,h,x,l in((0j,1,s,T/2,'s'),(1.45+0j,2,w,(T-1)/2,'τs')):
        q=o+Z[k];poly(ax,[o,o+x,q],'#eef4fa',lw=1.8);seg(ax,o+x,q,color=BLUE,lw=4);txt(ax,o+x+(.13 if k==1 else .17)+.5j*h,l,color=BLUE,fontsize=15);txt(ax,o+Z[k]/2+(-.08+.1j if k==1 else -.13+.04j),'1',fontsize=14);ax.add_patch(Arc((o.real,0),.44,.44,theta1=0,theta2=36*k,color=INK));txt(ax,o+(.36+.1j if k==1 else .15+.09j),f'{36*k}°',fontsize=12 if k==1 else 10)
    fin(ax,-.15,2.15,-.25,1.15);ax.set_title('The two heights: s = sin 36°, τs = sin 72°',fontsize=13);save(f,'53_tile_areas')
def f_closed():
    f,a=plt.subplots(1,3,figsize=(13,4.3));G='#1c7a3a';V='#8a3fa8';O='#b4531a'
    def walk(ax,steps,cols,names,off=.3):
        p=0j
        for v,c,n in zip(steps,cols,names): arrow(ax,p,p+v,c=c,lw=2.6);txt(ax,p+v/2-1j*v/abs(v)*(off*(2.05 if len(n)>1 and v.real==0 else 1)),n,color=c,fontsize=11.5);p+=v
        return p
    for ax in a:
        for k in range(-1,6): ax.plot([k,k],[-1,4],color='#dfe6ec',lw=.8,zorder=0)
        for k in range(-1,5): ax.plot([-1,5],[k,k],color='#dfe6ec',lw=.8,zorder=0)
    ax=a[0];e=walk(ax,(3,2j,-3),(BLUE,O,G),('(3, 0)','(0, 2)','(−3, 0)'),.38);ax.plot([0,0],[0,2],color=RED,ls='--',lw=1.6);ax.plot(0,2,'o',color=RED);txt(ax,-.6+2.05j,'end',color=RED,weight='bold')
    ax.set_title('Open: the sum is (0, 2)',fontsize=13)
    ax=a[1];walk(ax,(3,2j,-3,-2j),(BLUE,O,G,V),('(3, 0)','(0, 2)','(−3, 0)','(0, −2)'),.38);ax.set_title('Closed: the sum is (0, 0)',fontsize=13)
    ax=a[2];S=(3,1+2j,-2+1j);C=(BLUE,O,G);walk(ax,S,C,'123');e=walk(ax,S[::-1],C[::-1],'321',-.3);ax.plot(e.real,e.imag,'o',color=RED);txt(ax,e+.4j,'same end',color=RED,weight='bold');ax.set_title('Another order: another path, the same end',fontsize=13)
    for ax,x in zip(a,(-.6,-.6,-.55)): ax.plot(0,0,'o',color=INK);txt(ax,x-.35j,'start',weight='bold');fin(ax,-2.6,5.1,-1.1,4.1)
    save(f,'46_closed_walks')
if __name__=='__main__':
    import sys
    from multiprocessing import Pool
    F=sys.argv[1:] or [k for k in globals() if k.startswith('f_')]
    with Pool(3) as p: [r.get() for r in [p.apply_async(globals()[k]) for k in F]]
