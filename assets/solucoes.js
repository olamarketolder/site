/* Marketolder · exemplos de ferramentas na página inicial (negócios, nomes e preços inventados) */
(function(){
  var d=document, $=function(i){return d.getElementById(i)};
  var eur=new Intl.NumberFormat('pt-PT',{style:'currency',currency:'EUR'});
  var num=new Intl.NumberFormat('pt-PT',{maximumFractionDigits:1});
  var li=function(h,c){return '<li'+(c?' class="'+c+'"':'')+'>'+h+'</li>'};

  /* 1. Orçamentos: roupeiro por medida, altura 2,50 m */
  if($('o-l')){
    var acab={mel:175,lac:285,car:340}, qual='mel';
    var orc=function(){
      var L=+$('o-l').value, a=L*2.5/100, p=Math.max(2,Math.round(L/50));
      var linhas=[['Estrutura e frentes, '+num.format(a)+' m²',a*acab[qual]],[p+' portas de batente',p*18],['Transporte e montagem',120]];
      var s=linhas.reduce(function(t,x){return t+x[1]},0);
      linhas.push(['IVA a 23%',s*.23]);
      $('o-lv').textContent=(L/100).toFixed(2).replace('.',',')+' m';
      $('o-linhas').innerHTML=linhas.map(function(x){return li('<span>'+x[0]+'</span><span>'+eur.format(x[1])+'</span>')}).join('');
      $('o-tot').textContent=eur.format(s*1.23);
    };
    $('o-l').addEventListener('input',orc);
    $('o-acab').addEventListener('click',function(e){
      var b=e.target.closest('button'); if(!b)return; qual=b.dataset.k;
      [].forEach.call(this.children,function(x){x.setAttribute('aria-pressed',x===b)}); orc();
    });
    orc();
  }

  /* 2. Encomendas do talho */
  if($('e-lista')){
    var enc=[
      {h:'09h00',n:'D. Fátima',p:'Lombo',k:1.5},
      {h:'09h30',n:'Café Central',p:'Bifanas',k:4},
      {h:'11h00',n:'Rui Peixoto',p:'Cabrito',k:2}
    ];
    var lista=function(){
      $('e-lista').innerHTML=enc.map(function(e,i){
        return li('<span class="h">'+e.h+'</span><span><b>'+e.n+'</b><small>'+e.p+', '+num.format(e.k)+' kg'+(e.o?', '+e.o:'')+'</small></span><button type="button" data-i="'+i+'" aria-pressed="'+!!e.f+'" aria-label="'+e.n+': '+(e.f?'pronta':'marcar como pronta')+'">'+(e.f?'Pronta':'Preparar')+'</button>',(e.f?'feita ':'')+(e.nova?'nova':''));
      }).join('');
      var s={}; enc.forEach(function(e){if(!e.f)s[e.p]=(s[e.p]||0)+e.k});
      var k=Object.keys(s);
      $('e-prep').innerHTML=k.length?'<b>Falta preparar:</b> '+k.map(function(x){return x.toLowerCase()+' '+num.format(s[x])+' kg'}).join(', ')+'.':'<b>Está tudo pronto</b> para sábado.';
    };
    $('e-lista').addEventListener('click',function(ev){
      var b=ev.target.closest('button'); if(!b)return; var i=+b.dataset.i;
      enc[i].f=!enc[i].f; lista(); $('e-lista').querySelector('[data-i="'+i+'"]').focus();
    });
    $('e-junta').addEventListener('click',function(){
      enc.splice(2,0,{h:'10h00',n:'Sr. Antunes',p:'Cabrito',k:3,o:'já partido',nova:1}); lista();
      this.disabled=true; this.textContent='Já está na lista'; this.style.textDecoration='none';
    });
    lista();
  }

  /* 3. Marcações: horas de 30 em 30 minutos, das 14h00 às 17h30 */
  if($('m-horas')){
    var ocup={0:['Teresa','Corte'],4:['Inês','Cor'],5:0,6:0}, dur={Corte:1,Cor:3}, serv='Corte', minha=null;
    var hora=function(s){return (14+Math.floor(s/2))+'h'+(s%2?'30':'00')};
    var livre=function(s){for(var i=0;i<dur[serv];i++)if((s+i) in ocup||s+i>7)return false;return true};
    var marc=function(){
      var h=''; for(var s=0;s<8;s++)h+='<button type="button" data-s="'+s+'" aria-pressed="'+(minha===s)+'"'+(livre(s)?'':' disabled')+'>'+hora(s)+'</button>';
      $('m-horas').innerHTML=h;
      var ag=[[0,'Teresa','Corte'],[4,'Inês','Cor']]; if(minha!==null)ag.push([minha,'Marta',serv]);
      ag.sort(function(a,b){return a[0]-b[0]});
      $('m-dia').innerHTML=ag.map(function(x){return li('<span>'+hora(x[0])+' às '+hora(x[0]+dur[x[2]])+'</span><span>'+x[1]+', '+x[2].toLowerCase()+'</span>',x[1]==='Marta'?'nova':'')}).join('');
      $('m-est').textContent=minha===null?'Escolha uma hora livre, como se fosse a Marta.':'Marcado para terça, às '+hora(minha)+'. A Marta recebe a confirmação e você não atendeu o telefone.';
    };
    $('m-horas').addEventListener('click',function(e){
      var b=e.target.closest('button'); if(!b||b.disabled)return; var s=+b.dataset.s; minha=s; marc(); $('m-horas').children[s].focus();
    });
    $('m-serv').addEventListener('click',function(e){
      var b=e.target.closest('button'); if(!b)return; serv=b.dataset.k; minha=null;
      [].forEach.call(this.children,function(x){x.setAttribute('aria-pressed',x===b)}); marc();
    });
    marc();
  }

  /* 4. Preparação de obra: pintura. 1 litro cobre cerca de 10 m² por demão. */
  if($('p-m')){
    var itens=[
      ['Tinta branca, duas demãos',function(m){return Math.ceil(m*2/10)+' L'}],
      ['Primário',function(m){return Math.ceil(m/10)+' L'}],
      ['Fita de pintor',function(m){return Math.ceil(m/25)+' rolos'}],
      ['Plástico de proteção',function(m){return Math.ceil(m*.6/20)*20+' m²'}],
      ['Escada e extensível',function(){return '1'}]
    ];
    $('p-lista').innerHTML=itens.map(function(x,i){return '<li><label><input type="checkbox" id="p-c'+i+'"'+(i===4?' checked':'')+'><span>'+x[0]+'</span><b></b></label></li>'}).join('');
    var obra=function(){
      var m=+$('p-m').value, c=$('p-lista').querySelectorAll('input'), n=0;
      $('p-mv').textContent=m+' m²';
      [].forEach.call($('p-lista').querySelectorAll('b'),function(b,i){b.textContent=itens[i][1](m)});
      [].forEach.call(c,function(x){if(x.checked)n++});
      $('p-est').textContent=n===itens.length?'Carrinha carregada. Pode arrancar.':'Na carrinha: '+n+' de '+itens.length+'.';
    };
    $('p-m').addEventListener('input',obra); $('p-lista').addEventListener('change',obra); obra();
  }

  /* O papelinho em branco: o que a pessoa escrever segue na mensagem de WhatsApp */
  if($('b-txt')){
    var liga=$('b-wa');
    var poe=function(){
      var t=$('b-txt').value.trim();
      liga.href='https://wa.me/351913499910?text='+encodeURIComponent('Olá, Luís! Vim pelo site da Marketolder.'+(t?'\n\nO que me rouba tempo: '+t:''));
    };
    $('b-txt').addEventListener('input',poe); poe();
  }
})();
