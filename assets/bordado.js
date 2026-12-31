/* Bordado: cada nome e uma lista de pontos (borda.py). Desenha-se ponto a ponto, com o brilho da linha a depender da direcao. */
{const calma=matchMedia('(prefers-reduced-motion:reduce)').matches,COR={ouro:[214,177,96],creme:[242,233,210],cafe:[58,35,16]};
const borda=el=>{const pq=el.dataset.b=='p',N=window.PONTOS[pq?'p':'g'],ls=el.querySelector('i').innerHTML.split(/<br\s*\/?>/).map(t=>t.trim()),cs=getComputedStyle(el),fs=parseFloat(cs.fontSize),D=Math.max(2,Math.min(3,devicePixelRatio||1)),m=fs*.3,al=parseFloat(cs.lineHeight)/fs||1.12;
const larg=ls.map(t=>[...t].reduce((s,h)=>s+(N.g[h]?N.g[h][0]/1000:N.esp),0)),w=Math.max(...larg),meio=cs.textAlign=='center',P=[];
ls.forEach((t,l)=>{let px=meio?(w-larg[l])/2:0;for(const h of t){const q=N.g[h];if(!q){px+=N.esp;continue}for(let i=1;i<q.length;i+=5)P.push(q[i],q[i+1]+px*1000,q[i+2]+l*al*1000,q[i+3]+px*1000,q[i+4]+l*al*1000);px+=q[0]/1000}});
const c=document.createElement('canvas');c.setAttribute('aria-hidden','true');const W=w*fs+2*m,H=((ls.length-1)*al+1.3)*fs+2*m;c.width=W*D;c.height=H*D;c.style.cssText=`width:${W}px;height:${H}px;left:${meio?(el.clientWidth-W)/2:-m}px;top:${-m-fs*.93+al*fs*.5+fs*.3}px`;const x=c.getContext('2d');x.scale(D,D);x.lineCap='round';
const base=.93*fs+m,k=fs/1000,co=COR[el.dataset.l||'creme'],n=P.length/5,lw=fs*N.passo*1.2;let g=9;const r=()=>(g=(g*16807)%2147483647)/2147483647;
const tom=f=>`rgb(${co.map(v=>Math.max(0,Math.min(255,v*f))|0)})`;
const ponto=(i,q)=>{const o=i*5,t=P[o],a=m+P[o+1]*k,b=base+P[o+2]*k,c1=m+P[o+3]*k,d=base+P[o+4]*k,e=a+(c1-a)*q,f=b+(d-b)*q,an=Math.atan2(d-b,c1-a),br=(t?.90+.16*Math.abs(Math.cos(an+.5)):.86)*(.95+.1*r());
x.lineWidth=lw*1.25;x.strokeStyle=tom(br*.60);x.beginPath();x.moveTo(a,b);x.lineTo(e,f);x.stroke();
x.lineWidth=lw*.86;x.strokeStyle=tom(br*.93);x.beginPath();x.moveTo(a,b);x.lineTo(e,f);x.stroke();
if(t&&q==1){x.lineWidth=lw*.5;x.strokeStyle=tom(br*1.12);x.beginPath();x.moveTo(a+(e-a)*.24,b+(f-b)*.24);x.lineTo(a+(e-a)*.74,b+(f-b)*.74);x.stroke()}};
el.classList.add('bord');el.append(c);let i=0;return dur=>new Promise(fim=>{if(calma||!dur){for(;i<n;i++)ponto(i,1);return fim()}
let t0;const passo=t=>{t0??=t;const u=Math.min(1,(t-t0)/dur),ate=((u<.5?2*u*u:1-2*(1-u)*(1-u))*.3+u*.7)*n;while(i<Math.min(n,ate|0))ponto(i++,1);if(u<1)requestAnimationFrame(passo);else{for(;i<n;i++)ponto(i,1);fim()}};requestAnimationFrame(passo)})};
/* Uma só linha: borda o nome, depois a frase, e só então passa ao tecido de baixo.
   Na página inicial repete-se ao abrir ou atualizar; ao voltar de um serviço já está tudo bordado. */
let visto=0;try{visto=sessionStorage.getItem('bordou');sessionStorage.setItem('bordou',1)}catch(e){}
const casa=document.body.classList.contains('casa'),nav=performance.getEntriesByType('navigation')[0],quieto=casa&&visto&&!(nav&&nav.type=='reload');
if(!quieto)document.documentElement.classList.add('encaixa');
const E=[...document.querySelectorAll('[data-b]')].map(e=>[e,borda(e)]);
(async()=>{if(!quieto&&!calma)await new Promise(r=>setTimeout(r,casa?1250:350));let q=0;
for(const [e,f] of E){const p=e.dataset.b=='p';await f(quieto?0:casa?(p?(q==1?520:380):(q++?640:1050)):p?700:1000)}})();
document.addEventListener('click',e=>{const d=document.querySelector('.menu details[open]');if(d&&!d.contains(e.target))d.open=false})}
