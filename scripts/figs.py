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
    A=0j;B=1+0j;C=T*cmath.exp(1j*2*math.pi/5);D=B+(C-B)*(1/T)/1  # BD=1/tau
    poly(ax,[A,B,C],'#eef4fa',lw=1.6);ax.plot([A.real,D.real],[A.imag,D.imag],color=RED,lw=2)
    for z,t in((A-.09-.05j,'A'),(B+.09-.05j,'B'),(C+.08j,'C'),(D+.12+.03j,'D')): txt(ax,z,t,fontsize=14,weight='bold')
    txt(ax,.5-.09j,'1');txt(ax,C/2-.12,'x');txt(ax,(D+C)/2+.1,'1');txt(ax,(B+D)/2+.2,'x − 1');txt(ax,D/2+.05+.1j,'1',color=RED)
    for v,u,w,l,r in((A,B,D,'36°',.36),(A,D,C,'36°',.45),(B,C,A,'72°',.2),(C,A,B,'36°',.42)):
        d=(u-v)/abs(u-v)+(w-v)/abs(w-v);txt(ax,v+d/abs(d)*r,l,fontsize=9,color=MUT)
    fin(ax,-.4,1.6,-.25,1.7);ax.set_title('Golden triangle: x/1 = 1/(x − 1), so x = τ',fontsize=13)
    ax=a[1];p=[T*z for z in Z];poly(ax,p,DEC,lw=1.5)
    for z in p: ax.plot([0,z.real],[0,z.imag],color='#8fb3d1',lw=.9)
    poly(ax,[0j,p[0],p[1]],'#9cc6ea',lw=1.6);txt(ax,(p[0]+p[1])/2+.15+.08j,'1',fontsize=13);txt(ax,p[0]/2-.12j,'τ',fontsize=14);txt(ax,.62*cmath.exp(1j*math.pi/10),'36°',fontsize=10)
    m=(p[2]+p[3])/2;ax.plot([0,m.real],[0,m.imag],color=RED,lw=2);txt(ax,m*.62+.14,'ρ',color=RED,fontsize=15)
    fin(ax,-1.9,2,-1.75,1.75);ax.set_title('Decagon = 10 golden triangles, radius τ, apothem ρ',fontsize=13);save(f,'03_golden')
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
    f,a=plt.subplots(1,2,figsize=(14,6),gridspec_kw=dict(width_ratios=[1.5,1]));ax=a[0];draw(ax,Rm,fs=11,hl=(0,7));ax.set_title('Ring of 14 decagons, gap code 43212134321213',fontsize=13)
    ax=a[1];poly(ax,vpts(void(Rm)),VOID,ec='none')
    for i in(0,7): poly(ax,Rm['D'][i],'#ffd9d9')
    A=-.5+1j*rho;B=.5+1j*rho;dl=(7-4*T)/2+1j*s/T
    ax.plot([A.real,B.real],[A.imag]*2,color=INK,lw=4);ax.plot([(A+dl).real,(B+dl).real],[(A+dl).imag]*2,color=INK,lw=4)
    Q=1j*(rho+s/T);ax.plot([0,0],[rho,Q.imag],'--',color=RED);ax.plot(0,Q.imag,'o',color=RED,ms=8)
    for z,t in((A-.07j,'A'),(B-.07j,'B'),(A+dl+.07j,'C'),(B+dl+.07j,'D')): txt(ax,z,t,fontsize=14)
    txt(ax,Q+.08j,'Q',color=RED,fontsize=14);txt(ax,.24+1j*(rho+.18),'a ≈ 0.363',color=RED,fontsize=11);txt(ax,1j*(rho-.2),'decagon 0');txt(ax,.26+1j*(rho+.6),'decagon 7')
    ax.set_xlim(-1,1.3);ax.set_ylim(rho-.35,rho+.8);ax.set_aspect('equal');ax.set_xticks([]);ax.set_yticks([]);ax.set_title('The narrow passage, enlarged',fontsize=13);save(f,'07_ring14')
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
    txt(ax,-.1+.25j,'disk τ ≈ 1.618',fontsize=10);txt(ax,L/2+1.27j,'disk R ≈ 1.075',color=RED,fontsize=10);fin(ax,-1.8,5.5,-1.8,1.8);ax.set_title('Put every piece inside a disk',fontsize=13)
    ax=a[1];U,V,X=0j,3.6+0j,2.6+2.6j;M=(U+V)/2
    for x,y,c in((U,V,INK),(X,U,INK),(X,V,INK),(X,M,RED)): ax.plot([x.real,y.real],[x.imag,y.imag],color=c,lw=2)
    for z,t in((U-.2,'U'),(V+.2,'V'),(X+.2j,'X'),(M-.22j,'M')): txt(ax,z,t,fontsize=14)
    txt(ax,.9+1.4j,'≥ d',fontsize=12);txt(ax,3.45+1.4j,'≥ d',fontsize=12);txt(ax,2.0+1.2j,'?',color=RED,fontsize=15);txt(ax,.9-.2j,'L/2');txt(ax,2.8-.2j,'L/2');fin(ax,-.5,4.2,-.5,3);ax.set_title('Median: |XM|² = ½(|XU|² + |XV|²) − L²/4',fontsize=13);save(f,'09_clearance')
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
    f,a=plt.subplots(1,2,figsize=(12,4.6));ax=a[0];u=2+.6j;v=.7+1.5j
    arrow(ax,0j,u);arrow(ax,u,u+v,c='#2c6fa8');arrow(ax,0j,u+v,c=RED);txt(ax,u/2-.2j,'u',fontsize=15);txt(ax,u+v/2+.2,'v',fontsize=15);txt(ax,(u+v)/2-.35+.05j,'u + v',fontsize=14,color=RED);fin(ax,-.3,3.4,-.4,2.4);ax.set_title('Add steps head to tail',fontsize=13)
    ax=a[1];z=1.7*cmath.exp(1j*.35);w=z*Z[1]
    arrow(ax,0j,z);arrow(ax,0j,w,c=RED);ax.add_patch(Arc((0,0),1.6,1.6,theta1=math.degrees(.35),theta2=math.degrees(.35)+36,color=RED));txt(ax,z*1.1,'z',fontsize=15);txt(ax,w*1.12,'ζz',fontsize=15,color=RED);txt(ax,1.02*cmath.exp(1j*(.35+math.pi/10)),'36°',color=RED);ax.axhline(0,color='#c5d0d8',lw=.8,zorder=0);ax.axvline(0,color='#c5d0d8',lw=.8,zorder=0);fin(ax,-.4,2.2,-.3,2.0);ax.set_title('Multiplying by ζ turns an arrow by 36°',fontsize=13);save(f,'16_vectors')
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
if __name__=='__main__':
    import sys
    from multiprocessing import Pool
    F=sys.argv[1:] or [k for k in globals() if k.startswith('f_')]
    with Pool(3) as p: [r.get() for r in [p.apply_async(globals()[k]) for k in F]]
