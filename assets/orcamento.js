/* Marketolder · demonstração do software de orçamentos (empresa e preços fictícios: Três Anéis, carpintaria) */
(function(){
  var d=document, $=function(id){return d.getElementById(id)};
  if(!$('demo'))return;

  /* Tabela de preços (sem IVA). Na ferramenta real, vem da base de dados do cliente. */
  var BASE=[
    {g:'Estrutura e frentes'},
    {k:'mel',n:'Melamina branca',u:'€/m²',v:175},
    {k:'lac',n:'Lacado mate',u:'€/m²',v:285},
    {k:'car',n:'Folha de carvalho',u:'€/m²',v:340},
    {g:'Portas'},
    {k:'bat',n:'Porta de batente, dobradiças de fecho suave',u:'€/un.',v:18},
    {k:'cor',n:'Porta de correr, sistema de fecho suave',u:'€/un.',v:95},
    {g:'Interior'},
    {k:'gav',n:'Gaveta interior',u:'€/un.',v:65},
    {k:'sap',n:'Sapateira extraível',u:'€',v:90},
    {k:'led',n:'Iluminação LED com sensor',u:'€',v:120},
    {g:'Transporte e montagem'},
    {k:'mbr',n:'Concelho de Braga',u:'€',v:120},
    {k:'mdi',n:'Resto do distrito',u:'€',v:180},
    {g:'Impostos'},
    {k:'iva',n:'IVA',u:'%',v:23}
  ];
  var P={}, P0={};
  BASE.forEach(function(r){if(r.k){P[r.k]=r.v;P0[r.k]=r.v}});
  var NOMES={mel:'melamina branca',lac:'lacado mate',car:'folha de carvalho'};

  var eur=new Intl.NumberFormat('pt-PT',{style:'currency',currency:'EUR'});
  var num=new Intl.NumberFormat('pt-PT',{maximumFractionDigits:2});
  var f=function(v){return eur.format(v)};

  /* Datas da proposta */
  var hoje=new Date(), val=new Date(hoje.getTime()+30*864e5);
  var dt=function(x){return x.toLocaleDateString('pt-PT',{day:'2-digit',month:'2-digit',year:'numeric'})};
  $('p-data').textContent=dt(hoje); $('p-val').textContent=dt(val);

  /* ----- Tabela de preços editável ----- */
  var corpo=$('d-tab-corpo');
  BASE.forEach(function(r){
    var tr=d.createElement('tr');
    if(r.g){tr.className='grupo';tr.innerHTML='<td colspan="2">'+r.g+'</td>'}
    else{
      tr.dataset.k=r.k;
      tr.innerHTML='<td><label for="pr-'+r.k+'">'+r.n+'</label></td><td><input id="pr-'+r.k+'" type="text" inputmode="decimal" value="'+num.format(r.v)+'"><span class="un">'+r.u+'</span></td>';
    }
    corpo.appendChild(tr);
  });
  var lerNum=function(s){var x=parseFloat(String(s).replace(/\s/g,'').replace(',','.'));return isFinite(x)&&x>=0?x:null};
  corpo.addEventListener('input',function(e){
    var tr=e.target.closest('tr'); if(!tr||!tr.dataset.k)return;
    var x=lerNum(e.target.value); if(x===null)return;
    P[tr.dataset.k]=x; marca(); calcula(true);
  });
  corpo.addEventListener('change',function(e){
    var tr=e.target.closest('tr'); if(!tr||!tr.dataset.k)return;
    e.target.value=num.format(P[tr.dataset.k]);
  });
  function marca(){
    var n=0;
    [].forEach.call(corpo.querySelectorAll('tr[data-k]'),function(tr){var m=P[tr.dataset.k]!==P0[tr.dataset.k];tr.classList.toggle('mudou',m);if(m)n++});
    var c=$('cont-mud'); c.hidden=!n; c.textContent=n;
  }
  $('d-repor').addEventListener('click',function(){
    for(var k in P0)P[k]=P0[k];
    [].forEach.call(corpo.querySelectorAll('tr[data-k]'),function(tr){tr.querySelector('input').value=num.format(P[tr.dataset.k])});
    marca(); calcula(true);
  });

  /* ----- Separadores ----- */
  var tabs=[$('tab-novo'),$('tab-precos')], pns=[$('pn-novo'),$('pn-precos')];
  function abre(i,foco){
    tabs.forEach(function(t,j){t.setAttribute('aria-selected',i===j);t.tabIndex=i===j?0:-1;pns[j].hidden=i!==j});
    if(foco)tabs[i].focus();
  }
  tabs.forEach(function(t,i){
    t.addEventListener('click',function(){abre(i)});
    t.addEventListener('keydown',function(e){if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();abre(1-i,true)}});
  });

  /* ----- Formulário ----- */
  var gav=2;
  var larg=$('d-larg'), alt=$('d-alt');
  function trilho(r){r.style.setProperty('--p',((r.value-r.min)/(r.max-r.min)*100)+'%')}
  [larg,alt].forEach(function(r){r.addEventListener('input',function(){trilho(r);calcula()});trilho(r)});
  $('gav-menos').addEventListener('click',function(){if(gav>0){gav--;calcula()}});
  $('gav-mais').addEventListener('click',function(){if(gav<6){gav++;calcula()}});
  $('pn-novo').addEventListener('change',function(){calcula()});
  $('d-nome').addEventListener('input',function(){calcula()});

  var antes={}, totAnim=null, totAtual=null;
  function val_(name){var r=d.querySelector('input[name="'+name+'"]:checked');return r?r.value:''}

  function calcula(dePrecos){
    var L=+larg.value, A=+alt.value;
    $('o-larg').innerHTML=L+'<small>cm</small>'; $('o-alt').innerHTML=A+'<small>cm</small>';
    $('d-gav').textContent=gav; $('gav-menos').disabled=gav<=0; $('gav-mais').disabled=gav>=6;
    [].forEach.call(d.querySelectorAll('[data-preco]'),function(s){s.textContent=num.format(P[s.dataset.preco])+' €/m²'});

    var portas=val_('portas'), acab=val_('acab'), zona=$('d-zona').value;
    var area=Math.round(L*A/100)/100; // m², 2 casas
    var nP=portas==='correr'?(L<=200?2:L<=300?3:4):Math.max(2,Math.round(L/50));
    var linhas=[];
    linhas.push({id:'rp',d:'Roupeiro por medida',s:L+' × '+A+' × 60 cm, estrutura e frentes em '+NOMES[acab],q:area,qt:num.format(area)+' m²',u:P[acab]});
    if(portas==='correr')linhas.push({id:'pt',d:'Portas de correr',s:'Sistema de correr com fecho suave',q:nP,qt:nP,u:P.cor});
    else linhas.push({id:'pt',d:'Portas de batente',s:'Dobradiças com fecho suave',q:nP,qt:nP,u:P.bat});
    if(gav>0)linhas.push({id:'gv',d:'Gavetas interiores',s:'Corrediças de extração total',q:gav,qt:gav,u:P.gav});
    if($('d-sap').checked)linhas.push({id:'sp',d:'Sapateira extraível',q:1,qt:1,u:P.sap});
    if($('d-led').checked)linhas.push({id:'ld',d:'Iluminação LED com sensor',s:'Liga ao abrir a porta',q:1,qt:1,u:P.led});
    linhas.push({id:'mt',d:'Transporte e montagem',s:zona==='braga'?'Concelho de Braga':'Resto do distrito de Braga',q:1,qt:1,u:zona==='braga'?P.mbr:P.mdi});

    var sub=0, html='';
    linhas.forEach(function(l){
      l.t=Math.round(l.q*l.u*100)/100; sub+=l.t;
      var assin=l.id+'|'+l.qt+'|'+l.u+'|'+(l.s||'');
      var novo=antes[l.id]!==undefined&&antes[l.id]!==assin||antes[l.id]===undefined&&Object.keys(antes).length;
      l.assin=assin;
      html+='<tr'+(novo?' class="novo"':'')+'><td>'+l.d+(l.s?'<small>'+l.s+'</small>':'')+'</td><td>'+l.qt+'</td><td>'+f(l.u)+'</td><td>'+f(l.t)+'</td></tr>';
    });
    antes={}; linhas.forEach(function(l){antes[l.id]=l.assin});
    $('p-linhas').innerHTML=html;
    sub=Math.round(sub*100)/100;
    var iva=Math.round(sub*P.iva)/100, tot=Math.round((sub+iva)*100)/100;
    $('p-sub').textContent=f(sub); $('p-iva').textContent=f(iva); $('p-iva-t').textContent='IVA ('+num.format(P.iva)+'%)';
    anima(tot);

    var nome=$('d-nome').value.trim()||'Cliente';
    $('p-cli').textContent=nome;
    $('p-zona').textContent=zona==='braga'?'Concelho de Braga':'Distrito de Braga';

    var txt='Olá '+nome.split(' ')[0]+'! Segue a proposta de orçamento n.º 2026/0147 da Três Anéis para o seu roupeiro por medida ('+L+' × '+A+' cm, '+NOMES[acab]+'). Total: '+f(tot)+', com IVA incluído. Fica válida até '+dt(val)+'. Qualquer dúvida, diga.';
    $('d-wa').href='https://wa.me/?text='+encodeURIComponent(txt);
  }

  var reduz=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function anima(alvo){
    var el=$('p-tot'), m=$('m-tot');
    if(totAtual===null||reduz){totAtual=alvo;el.textContent=f(alvo);m.textContent=f(alvo);return}
    var de=totAtual, t0=null; cancelAnimationFrame(totAnim);
    var passo=function(t){
      if(!t0)t0=t; var k=Math.min(1,(t-t0)/450), e=1-Math.pow(1-k,3);
      totAtual=de+(alvo-de)*e; var s=f(Math.round(totAtual*100)/100); el.textContent=s; m.textContent=s;
      if(k<1)totAnim=requestAnimationFrame(passo); else totAtual=alvo;
    };
    totAnim=requestAnimationFrame(passo);
  }

  /* Guardar em PDF: imprime só a proposta */
  $('d-pdf').addEventListener('click',function(){
    var caixa=d.createElement('div'); caixa.className='imprimir-aqui';
    caixa.appendChild($('proposta').cloneNode(true));
    d.body.appendChild(caixa); d.body.classList.add('a-imprimir');
    var limpa=function(){d.body.classList.remove('a-imprimir');if(caixa.parentNode)caixa.parentNode.removeChild(caixa);window.removeEventListener('afterprint',limpa)};
    window.addEventListener('afterprint',limpa);
    window.print(); setTimeout(limpa,1500);
  });

  /* Barra do total no telemóvel: aparece enquanto se preenche o formulário e esconde-se quando a proposta está à vista */
  var barra=$('d-barra');
  if('IntersectionObserver' in window){
    var vForm=false, vProp=false;
    var poe=function(){barra.classList.toggle('ver',vForm&&!vProp)};
    new IntersectionObserver(function(es){vForm=es[0].isIntersecting;poe()},{threshold:0,rootMargin:'-30% 0px -30% 0px'}).observe(d.querySelector('.demo-esq'));
    new IntersectionObserver(function(es){vProp=es[0].isIntersecting;poe()},{threshold:0,rootMargin:'0px 0px -15% 0px'}).observe($('d-dir'));
  }

  calcula();
})();
