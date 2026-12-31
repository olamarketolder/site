# Tecidos desenhados em código, fio a fio (sarja 2/2). Sem IA.
import numpy as np
from PIL import Image
N=960;T=2;K=N//T
R=np.random.default_rng(7)
def h(c): return np.array([int(c[i:i+2],16) for i in(1,3,5)],float)
def suave(s,sy=None):
    n=R.standard_normal((N,N)); fx=np.fft.fftfreq(N)[None];fy=np.fft.fftfreq(N)[:,None]
    f=np.exp(-2*np.pi**2*((s*fx)**2+((sy or s)*fy)**2)); r=np.fft.ifft2(np.fft.fft2(n)*f).real
    return r/r.std()
def tece(nome,warp,weft,espinha=0,mescla=.05,contraste=.34,cheio=()):
    y,x=np.mgrid[0:N,0:N];tx=x//T;ty=y//T
    d=np.where((tx//(espinha or 1))%2,1,-1) if espinha else 1
    sobre=((tx+d*ty)%4)<2
    for q in cheio: sobre=sobre|(tx%q[0]==q[1])
    W=warp[:,None]*np.ones((1,1,1)) if 0 else warp
    c=np.where(sobre[...,None],W[tx],weft[ty])
    px=np.cos(((x%T)+.5)/T*2*np.pi-np.pi);py=np.cos(((y%T)+.5)/T*2*np.pi-np.pi)
    luz=np.where(sobre,1+contraste*.5*px,1-contraste*.55+contraste*.4*py)
    fio=1+mescla*(R.standard_normal((K,1))[ty,0]*.5+R.standard_normal((K,1))[tx,0]*.5)
    pelo=1+mescla*1.3*suave(.7,2.6)+mescla*.8*suave(2.6,.7)+.018*suave(14)
    c=c*(luz*fio*pelo)[...,None]
    Image.fromarray(np.clip(c,0,255).astype('uint8')).save('assets/'+nome+'.webp',quality=80,method=6)
def base(c,var=0,cores=()):
    a=np.tile(h(c),(K,1))
    for q,p in cores:
        m=R.random(K)<p; a[m]=h(q)
    return a*(1+var*R.standard_normal((K,1)))
def risca(a,c,passo,larg=1,ini=0):
    a=a.copy()
    for i in range(ini,K,passo): a[i:i+larg]=h(c)
    return a


P=lambda *q:np.concatenate([np.tile(np.r_[np.zeros(a),np.ones(b)],n) for a,b,n in q]).astype(int)
def fios(p,a,b,extra=(),var=.02):
    p=np.resize(p,K);c=np.where(p[:,None]==1,h(b),h(a))
    for passo,ini,larg,cor in extra:
        for i in range(ini,K,passo): c[i:i+larg]=h(cor)
    return c*(1+var*R.standard_normal((K,1)))
# Pied-de-poule miudo, verde sobre verde
p=P((4,4,1));tece('verde',fios(p,'#27503F','#356350'),fios(p,'#27503F','#356350'),contraste=.14,mescla=.03)
# Principe de Gales em camel, com um fio castanho muito fino
g=P((4,4,6),(2,2,12));e=[(96,71,1,'#7E5230')];tece('camel',fios(g,'#A17C49','#B8955F',e),fios(g,'#A17C49','#B8955F',e),contraste=.16,mescla=.03,cheio=[(96,71)])
# Olho de perdiz bordeaux
p=P((2,2,1));tece('bordeaux',fios(p,'#4C1722','#64283A'),fios(p,'#4C1722','#5E2433'),contraste=.17,mescla=.03)
# Sarja fina em azul-marinho, tom sobre tom, sem riscas
z=np.zeros(K,int);tece('marinho',fios(z,'#1B2745','#1B2745'),fios(z,'#2A3961','#2A3961'),contraste=.15,mescla=.028)
# Espinha fina em azeitona
tece('oliva',fios(z,'#5E5C40','#5E5C40'),fios(z,'#434230','#434230'),espinha=12,contraste=.15,mescla=.03)

# Flanela cinzento-antracite, lisa
tece('cinza',fios(z,'#37393D','#37393D'),fios(z,'#494B50','#494B50'),contraste=.12,mescla=.04)
