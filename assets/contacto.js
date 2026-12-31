/* Recado: segue por e-mail (Web3Forms). Se falhar ou demorar mais de 10 s, oferece o WhatsApp com tudo escrito. */
(()=>{const $=i=>document.getElementById(i),f=$('rec'),v=i=>$(i).value.trim();
/* ligacoes antigas, como pedido.html#presenca-mais, escolhem o servico certo */
const M={orcamentos:1,encomendas:2,agendamento:3,obra:4,ferramenta:5,duvida:6},h=decodeURIComponent(location.hash.slice(1));
const fim=()=>{f.hidden=true;$('r-fim').hidden=false;$('r-fim').focus()};
if(h=='enviado')return fim();$('r-s').selectedIndex=M[h]||0;
const erro=(i,t)=>{const e=$(i),a=$(i+'-e');a&&a.remove();e.classList.toggle('erro',!!t);t?e.setAttribute('aria-invalid','true'):e.removeAttribute('aria-invalid');if(t){const s=document.createElement('span');s.className='msg';s.id=i+'-e';s.textContent=t;e.after(s);e.setAttribute('aria-describedby',s.id)}return !t};
f.addEventListener('submit',async e=>{e.preventDefault();$('r-av').hidden=true;const c=v('r-c'),mail=/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(c),tel=c.replace(/\D/g,'').length>=9;
const a=erro('r-n',v('r-n')?'':'Diga-me o seu nome.'),b=erro('r-c',mail||(tel&&!c.includes('@'))?'':'Preciso de um telemóvel ou e-mail válido para lhe responder.');if(!a||!b){$(a?'r-c':'r-n').focus();return}
if($('botcheck').value)return fim();
const d=Object.fromEntries(new FormData(f));delete d.redirect;d.subject='Recado pelo site: '+d['Serviço']+(d['Negócio']?', '+d['Negócio']:'');if(mail)d.replyto=c;
const ok=$('r-ok');ok.disabled=true;ok.textContent='A enviar';const ctl=new AbortController,t=setTimeout(()=>ctl.abort(),10000);
try{const r=await(await fetch(f.action,{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify(d),signal:ctl.signal})).json();if(r.success!==true&&r.success!=='true')throw r.message;fim()}
catch(x){console.warn('Envio falhou:',x);$('r-wa').href='https://wa.me/351913499910?text='+encodeURIComponent(['Olá, Luís! Vim pelo site da Marketolder.','','Nome: '+d.Nome,d['Negócio']&&'Negócio: '+d['Negócio'],'Contacto: '+c,'Preciso de: '+d['Serviço'],d.Mensagem].filter((q,i)=>q||i==1).join('\n'));$('r-av').hidden=false;$('r-av').focus()}
finally{clearTimeout(t);ok.disabled=false;ok.textContent='Enviar recado'}})})();
