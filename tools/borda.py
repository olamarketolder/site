# Correr na raiz do repositorio: python3 tools/borda.py tools/libre-caslon-text.ttf .05 .004
# Transforma cada nome em pontos de bordado (ponto cheio): enchimento por baixo e pontos atravessados ao traco por cima.
import numpy as np,json,math,sys
from PIL import Image,ImageDraw,ImageFont
from skimage.morphology import skeletonize
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter1d as g1,label
S=400;F=ImageFont.truetype(sys.argv[1],S);PA=0;GR=0;rng=np.random.default_rng(3)
V=[(-1,0),(1,0),(0,-1),(0,1),(-1,-1),(-1,1),(1,-1),(1,1)]
def ramos(sk):
    pt=set(map(tuple,np.argwhere(sk)));viz=lambda p:[(p[0]+a,p[1]+b) for a,b in V if (p[0]+a,p[1]+b) in pt]
    no={p for p in pt if len(viz(p))!=2};vis=set();R=[]
    def anda(p,q):
        c=[p,q];vis.add(frozenset((p,q)))
        while c[-1] not in no:
            n=[r for r in viz(c[-1]) if r!=c[-2] and frozenset((c[-1],r)) not in vis and r not in c[-4:-1]]
            if not n:break
            vis.add(frozenset((c[-1],n[0])));c.append(n[0])
            if c[-1]==p:break
        return c
    for p in sorted(no,key=lambda t:t[1]):
        for q in viz(p):
            if frozenset((p,q)) not in vis:R.append(anda(p,q))
    usados={x for r in R for x in r}
    for p in sorted(pt-usados,key=lambda t:t[1]):
        if p in usados:continue
        q=viz(p)
        if q:c=anda(p,q[0]);R.append(c);usados|=set(c)
    return R
def letra(ch):
    w=int(F.getlength(ch)+S*.5);H=int(S*1.7);i=Image.new('L',(w,H));ImageDraw.Draw(i).text((S*.25,S*1.15),ch,font=F,fill=255,anchor='ls');M=np.asarray(i)>127
    if GR:M=edt(~M)<=GR*S
    ins=lambda x,y:0<=int(y)<H and 0<=int(x)<w and M[int(y),int(x)]
    D=edt(M);sk=skeletonize(M);out=[]
    # enchimento: linhas a 18 graus, cortadas pela letra, em pontos curtos desencontrados
    a=math.radians(-18);c,s=math.cos(a),math.sin(a);dg=int(math.hypot(w,H));t=-dg;k=0
    while t<dg:
        ini=None
        for u in range(-dg,dg,3):
            x=u*c-t*s;y=u*s+t*c;d=ins(x,y)
            if d and ini is None:ini=u
            if ini is not None and (not d or u-ini>S*.17+((k%3)*S*.03)):
                if u-ini>S*.015:out.append((0,ini*c-t*s,ini*s+t*c,u*c-t*s,u*s+t*c))
                ini=u if d else None
        t+=PA*1.05;k+=1
    # pintas (i, til): sem eixo, o proprio enchimento e o ponto de cima
    lb,q0=label(M);dono=lambda z:lb[min(H-1,int((z[2]+z[4])/2)),min(w-1,int((z[1]+z[3])/2))]
    peq={j for j in range(1,q0+1) if (lb==j).sum()<S*S*(.045 if GR else .022) and ch in 'ií.,“”?'}
    out=[((1 if dono(z) in peq else 0),)+z[1:] for z in out]
    # ponto cheio ao longo do eixo de cada traco
    L=[]
    for r in ramos(sk):
        p=np.array(r,float)[:,::-1]
        if len(p)<S*.09:continue
        fe=np.hypot(*(p[0]-p[-1]))<3
        q=np.stack([g1(p[:,j],S*.022,mode='wrap' if fe else 'nearest') for j in(0,1)],1)
        L.append(q)
    L.sort(key=lambda q:q[:,0].min())
    for q in L:
        if q[0,1]>q[-1,1] and abs(q[0,1]-q[-1,1])>S*.1:q=q[::-1]
        ds=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];n=max(2,int(ds[-1]/PA));u=np.linspace(0,ds[-1],n)
        x=np.interp(u,ds,q[:,0]);y=np.interp(u,ds,q[:,1]);tx,ty=np.gradient(x),np.gradient(y)
        an=g1(np.unwrap(np.arctan2(ty,tx)),1.2);
        for j in range(n):
            # ligeira inclinacao, como a mao de quem borda
            nx,ny=-math.sin(an[j]+.16),math.cos(an[j]+.16);r0=D[min(H-1,int(y[j])),min(w-1,int(x[j]))]*1.32+2;e=[]
            for sg in(1,-1):
                v=0
                while v<r0 and ins(x[j]+sg*nx*v,y[j]+sg*ny*v):v+=1
                v+=rng.uniform(-.3,1)*S*.006;e+=[x[j]+sg*nx*v,y[j]+sg*ny*v]
            if j%2:e=e[2:]+e[:2]
            if math.hypot(e[0]-e[2],e[1]-e[3])>S*.018:out.append((1,*e))
    return out
G=set('MarketingOrçamentosEncomendasMarcaçõesPreparação de obraFeito à sua medidaLuís TorresContacto')-{' '}
P=set(json.load(open('tools/letras.json')))-{' '}
N={}
# g: nomes, linha fina; p: frases, linha mais grossa para a letra e traco um pouco engrossado, como se faz em letra miuda
for est,cs,pa,gr in(('g',G,.025,0),('p',P,float(sys.argv[2]),float(sys.argv[3]))):
    PA=pa*S;GR=gr;N[est]=dict(passo=pa,esp=round(F.getlength(' ')/S,3),g={c:[int(F.getlength(c)/S*1000+(12 if est=='g' else 22))]+[int(round(v)) if i==0 else int(round((v/S-(.25 if i%2 else 1.15))*1000)) for z in letra(c) for i,v in enumerate(z)] for c in sorted(cs)})
open('assets/pontos.js','w',encoding='utf-8').write('window.PONTOS='+json.dumps(N,separators=(',',':'),ensure_ascii=False)+';')
