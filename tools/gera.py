import re,html
WA='https://wa.me/351913499910?text=Ol%C3%A1!%20Vim%20pelo%20site%20da%20Marketolder.'
G='<g stroke-width="26" stroke-linecap="round" stroke="currentColor">'+''.join(f'<path d="M0 20V-80" style="--a:{x}deg"{' class="meio"' if x==0 else ""}/>' for x in(-64,-32,32,64,0))+'</g>'
LEQ=f'<svg class="leque" viewBox="-170 -100 340 190" aria-hidden="true">{G}</svg>'
S=[('Marketing','marketing','verde','Traz clientes. É a minha formação.','#1E3A2F','“Trabalho bem, mas<br>ninguém me encontra.”','',''),
('Orçamentos','orcamentos','camel','O preço feito na hora','#6B4E2A','“Chego a casa e ainda<br>vou fazer orçamentos.”','Mete as medidas e a proposta sai feita, com os seus preços e o seu logótipo, ainda em casa do cliente.','Serve a carpintarias, serralharias, pinturas, eletricistas, jardins.'),
('Encomendas','encomendas','bordeaux','Tudo apontado num só sítio','#5E1F2B','“As encomendas andam<br>em papéis, e há sempre<br>um que se perde.”','Aponta uma vez e fica tudo numa lista, por hora, com o total do que é preciso preparar.','Serve a talhos, pastelarias, padarias, floristas, restaurantes.'),
('Marcações','marcacoes','marinho','O cliente marca sozinho','#1F2D50','“O telefone toca e eu<br>com as mãos ocupadas.”','O cliente vê as horas livres e marca sozinho, mesmo às onze da noite. A sua agenda fica logo certa.','Serve a cabeleireiros, barbearias, estética, oficinas, clínicas.'),
('Preparação de obra','obra','oliva','A lista do material certa','#454430','“Chego à obra e falta<br>sempre alguma coisa.”','Diz o tamanho da obra e a lista de material sai feita. A equipa risca o que já está na carrinha.','Serve a pinturas, remodelações, montagens, canalização, eletricidade.'),
('Feito à sua medida','medida','cinza','O que lhe faz falta e não está aqui','#3A3B3E','“O meu negócio não é<br>como os outros.”','Se o que lhe faz falta não está nos outros tecidos, faço-o de raiz para si. Primeiro percebo como trabalha, depois desenho a ferramenta à volta disso.','Por exemplo: o stock de uma loja, as horas da equipa, as revisões de uma oficina, os pagamentos por receber.')]
def fita(cm=64):
    q=37.8;o=[]
    for i in range(cm*10+1):
        x=6+i*q/10;a=13 if i%10==0 else 9 if i%5==0 else 5.5;o.append(f'M{x:.1f} 0v{a}')
    n=''.join(f'<text x="{6+i*q-3:.1f}" y="23">{i}</text>' for i in range(1,cm+1))
    return f'<div class="fita" aria-hidden="true"><svg width="{6+cm*q:.0f}" height="28"><path d="{"".join(o)}"/>{n}</svg></div>'
FT=fita()
def menu(a):
    sv=''.join(f'<a href="{x[1]}.html"><i style="--t:url({x[2]}.webp)"></i>{x[0]}</a>' for x in S)
    c=lambda h:' aria-current="page"' if a==h else ''
    return f'<nav class="menu" aria-label="Páginas"><a href="index.html"{c("index.html")}>Início</a><details{" class=aqui" if a=="serv" else ""}><summary>Serviços</summary><div>{sv}</div></details><a href="sobre.html"{c("sobre.html")}>Sobre</a><a href="contacto.html"{c("contacto.html")}>Contacto</a></nav>'
import os,json,hashlib
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BASE='https://marketolder.pt/'
V=lambda f:f'assets/{f}?v='+hashlib.md5(open('assets/'+f,'rb').read()).hexdigest()[:8]
oferta=lambda n,p,mes=0,desde=0:{"@type":"Offer","itemOffered":{"@type":"Service","name":n},"priceSpecification":{"@type":"UnitPriceSpecification","priceCurrency":"EUR",("minPrice" if desde else "price"):p,**({"unitCode":"MON"} if mes else {})}}
LD={"@context":"https://schema.org","@type":"ProfessionalService","name":"Marketolder","slogan":"Feito à medida para pequenos negócios","description":"Marketing e ferramentas à medida para pequenos negócios.","url":BASE,"email":"ola@marketolder.pt","telephone":"+351 913 499 910","logo":BASE+"assets/marketolder-simbolo-verde.png","image":BASE+"assets/partilha.png","address":{"@type":"PostalAddress","addressLocality":"Braga","addressCountry":"PT"},"areaServed":{"@type":"City","name":"Braga"},"knowsLanguage":"pt-PT",
"makesOffer":[oferta('Arranque',150),oferta('Presença',100,1),oferta('Presença+',150,1),oferta('Crescimento',250,1)]+[oferta(x[0]+(', ferramenta à medida' if x[1]!='medida' else ''),250,0,1) for x in S[1:]]}
def pg(f,t,desc,cls,body,extra='',js=''):
    u=BASE+('' if f=='index.html' else f);ld='<script type="application/ld+json">'+json.dumps(LD,ensure_ascii=False)+'</script>\n' if f=='index.html' else ''
    # caminhos: tudo o que nao e pagina vive em assets/
    body=re.sub(r'url\((\w+\.webp)\)',r'url(/assets/\1)',body);body=re.sub(r'(src|srcset)="([\w-]+\.(?:webp|jpg))"',r'\1="assets/\2"',body)
    body=body.replace('href="index.html"','href="./"')
    extra=extra.replace('exemplos.css',V('exemplos.css'));js=js.replace('exemplos.js',V('exemplos.js'))
    open(f,'w',encoding='utf-8').write(f'''<!DOCTYPE html>
<html lang="pt-PT"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{u}">
<meta name="theme-color" content="#1E3A2F"><meta name="format-detection" content="telephone=no">
<meta property="og:type" content="website"><meta property="og:locale" content="pt_PT"><meta property="og:site_name" content="Marketolder">
<meta property="og:title" content="{t}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{u}">
<meta property="og:image" content="{BASE}assets/partilha.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Feito à medida, bordado em tecido verde, com uma fita métrica de alfaiate">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="icon" href="assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="preload" href="assets/fonts/young-serif.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="assets/fonts/libre-franklin.woff2" as="font" type="font/woff2" crossorigin>
{ld}{extra}<link rel="stylesheet" href="{V('casa.css')}"></head><body class="{cls}">
{body}
{js}<script src="{V('pontos.js')}"></script><script src="{V('bordado.js')}"></script></body></html>
''')
PO='Precisa de outra coisa? <span style="white-space:nowrap">Diga-me</span> o que lhe rouba tempo.'
OUT=f'<div class="outra"><p>Precisa de outra coisa? <span style="white-space:nowrap">Diga-me</span> o que lhe rouba tempo.</p><a href="{WA}" target="_blank" rel="noopener">Mande-me uma mensagem pelo WhatsApp</a><small>Quem responde sou eu, o Luís.</small></div>'
pilha=''.join(f'<li class="t-{t}"><a href="{s}.html" style="--t:url({t}.webp);view-transition-name:pano-{s}"><b data-b="g" data-n="{s}"{" data-l=ouro" if s=="marketing" else " data-l=cafe" if s=="orcamentos" else ""}><i>{n}</i></b><span data-b="p"{" data-l=cafe" if s=="orcamentos" else ""}><i>{d}</i></span></a></li>' for n,s,t,d,*_ in S)
pg('index.html','Marketolder. Feito à medida para pequenos negócios em Braga','Marketing para ter mais clientes e ferramentas à medida para poupar tempo: orçamentos, encomendas, marcações e preparação de obra. Para pequenos negócios, em Braga.','casa',f'''<div class="foto"><picture><source media="(min-width:900px)" srcset="mesa.webp"><img fetchpriority="high" src="mesa-m.webp" width="1300" height="897" alt="Um alfaiate a trabalhar um tecido de lã sobre a mesa, com a fita métrica amarela ao pescoço"></picture><div class="logo">{LEQ}<span>Marketolder</span></div>{menu('index.html')}</div>
<main><h1>Feito à medida do seu negócio</h1><p class="sub">Marketing para ter mais clientes. Ferramentas para poupar tempo.</p>{FT}
<ul class="pilha">{pilha}</ul>{OUT.replace(PO,'Prefere falar já comigo?')}<p class="pe"><span>Braga</span> <a href="mailto:ola@marketolder.pt">ola@marketolder.pt</a></p></main>''')
DESC=['Google, redes sociais, logótipo e site para pequenos negócios em Braga. Arranque por 150 €, planos desde 100 € por mês.']+[f'{re.sub("<br>"," ",x[6])} Desde 250 €, uma só vez, mais 25 € por mês.' for x in S[1:5]]+['Uma ferramenta feita de raiz para o seu negócio: stock, horas da equipa, revisões, pagamentos. Desde 250 €, uma só vez, mais 25 € por mês.']
def serv(i,corpo):
    n,s,t,_,c,diz,*_r=S[i]
    am=''.join(f'<a href="{x[1]}.html" style="--t:url({x[2]}.webp)"{" aria-current=page" if j==i else ""}><i></i>{x[0]}</a>' for j,x in enumerate(S))
    pg(s+'.html',n+' para pequenos negócios em Braga. Marketolder' if i<5 else 'Ferramentas feitas à sua medida, em Braga. Marketolder',DESC[i],'serv',f'''<header><a class="logo" href="index.html" aria-label="Marketolder, início">{LEQ}<span>Marketolder</span></a>{menu('serv')}</header>
<nav class="am" aria-label="Serviços">{am}</nav>
<div class="pano t-{t}" style="--t:url({t}.webp);view-transition-name:pano-{s}"><h1 data-b="g" data-n="{s}"{" data-l=ouro" if s=="marketing" else " data-l=cafe" if s=="orcamentos" else ""}><i>{n}</i></h1><p data-b="p"{" data-l=cafe" if s=="orcamentos" else ""}><i>{diz}</i></p></div>
{FT}<main style="--p:{c}">{corpo}</main><footer>{OUT.replace(PO,'Prefere falar já comigo?' if i==5 else 'Quer uma assim, feita para o seu negócio?' if i else 'Diga-me o que faz e eu digo-lhe por onde começar.')}</footer>''','<link rel="stylesheet" href="exemplos.css">','<script src="exemplos.js"></script>')
for i in range(1,6):
    *_x,oq,sv=S[i]
    serv(i,f'''<div class="duas"><div class="txt"><p class="oq">{oq}</p><p class="serve">{sv}</p>
<dl><div><dt>Criação, uma só vez</dt><dd>desde 250 €</dd></div><div><dt>Manutenção, atualizações e apoio</dt><dd>25 €<small>/mês</small></dd></div></dl></div>
<div><h2>{"Tirar as medidas" if i==5 else "Experimente"}</h2><div class="x" id="x-{S[i][1]}"></div><p class="fic">{"Nada fica guardado aqui. O recado só segue quando o enviar no WhatsApp." if i==5 else "Exemplo ilustrativo. O negócio, os nomes e os preços são inventados."}</p></div></div>''')
PL=[('Arranque','150 €','uma só vez',['Ficha Google criada e otimizada','Instagram, Facebook e TikTok','Logótipo, animação e guia de identidade','Registo do domínio, se aplicável (o valor anual é pago por si)','Primeira publicação']),
('Presença','100 €','/mês',['1 publicação por semana','Design com a marca do seu negócio','Publicada por mim, no dia certo']),
('Presença+','150 €','/mês',['Tudo o que inclui o Presença','1 vídeo por mês, filmado no seu negócio','Ficha Google tratada e resposta a avaliações','Relatório mensal simples']),
('Crescimento','250 €','/mês',['Tudo o que inclui o Presença+','2 publicações por semana, uma em vídeo','Anúncios no Meta ou no Google (o orçamento é pago por si às plataformas)','Newsletter mensal'])]
serv(0,'''<div class="duas"><div class="txt"><p class="oq">Trato do Google, das redes, do logótipo e do site. Nos planos com vídeo, vou ao seu negócio fotografar e filmar, para se ver o que lá se faz de verdade.</p>
<div class="form"><h2>É a minha formação</h2><p>Sou licenciado em Marketing. Fui o melhor aluno do curso, com duas bolsas de excelência, e tenho mais de 200 horas de formação em marketing digital.</p></div></div>
<div><h2>Veja um mês de trabalho</h2><div class="x" id="x-marketing"></div><p class="fic">Exemplo ilustrativo. Os temas combinam-se consigo todos os meses.</p></div></div>'''
+'<div class="pl">'+''.join(f'<section><h2>{a}</h2><p class="v">{b}<small> {c}</small></p><ul>'+''.join(f'<li>{x}</li>' for x in l)+'</ul></section>' for a,b,c,l in PL)+'</div><h2 class="aj">Sites</h2><dl class="sites"><div><dt>Site de uma página</dt><dd>250 €</dd></div><div><dt>Site até 5 páginas</dt><dd>400 €</dd></div><div><dt>Loja online</dt><dd>desde 900 €</dd></div><div><dt>Manutenção de site</dt><dd>desde 15 € por mês</dd></div></dl><h2 class="aj">Pequenas ajudas</h2><dl class="sites"><div><dt>Kit de avaliações Google, com código QR</dt><dd>30 €</dd></div><div><dt>Menu digital, com código QR</dt><dd>25 €</dd></div><div><dt>WhatsApp Business configurado</dt><dd>30 €</dd></div><div><dt>Newsletter mensal</dt><dd>20 € por mês</dd></div></dl>')

CAB=lambda a:f'<header><a class="logo" href="index.html" aria-label="Marketolder, início">{LEQ}<span>Marketolder</span></a>{menu(a)}</header>'
pg('sobre.html','Sobre o Luís Torres. Marketolder, Braga','Quem está por trás da Marketolder: Luís Torres, licenciado em Marketing, melhor aluno do curso. Marketing e ferramentas à medida para pequenos negócios em Braga.','serv sob',f'''{CAB('sobre.html')}
<div class="pano t-verde fun" style="--t:url(verde.webp)"><div><img src="fundador.webp" width="960" height="1200" alt="Luís Torres, de blazer escuro, a sorrir"><div><h1 data-b="g" data-l="ouro"><i>Luís Torres</i></h1><p data-b="p"><i>Sou eu que faço,<br>e sou eu que atendo.</i></p></div></div></div>
<main style="--p:#1E3A2F"><div class="duas"><div class="txt"><p class="oq">A Marketolder faz marketing e ferramentas à medida para pequenos negócios, sobretudo na zona de Braga.</p><p class="oq">Comecei pelo marketing. Mas muitas vezes o que falta a um negócio não são clientes, é tempo. As ferramentas à medida nasceram daí.</p><p class="oq">Quando o trabalho o pede, chamo profissionais de confiança, como fotógrafos.</p></div>
<div><h2>Formação</h2><ul class="fm"><li>Licenciatura em Marketing</li><li>Melhor aluno do curso, com duas bolsas de excelência</li><li>Mais de 200 horas de formação em marketing digital</li></ul></div></div>
<div class="duas cam" id="cam"><img src="marco-prova.jpg" width="665" height="900" loading="lazy" alt="Marco de granito do Caminho de Santiago, com a vieira em azulejo e uma seta amarela pintada"><div>{LEQ}<h2>O símbolo vem do Caminho</h2><p class="oq">Quem faz o Caminho de Santiago segue setas amarelas pintadas nos muros e nos marcos de granito. Ninguém se perde.</p><p class="oq">O símbolo da Marketolder nasceu dessa seta. Os raios saem todos do mesmo ponto, como na vieira, e o do meio é diferente: é o cliente, sempre ao centro.</p></div></div></main>
<footer>{OUT}</footer>''')
pg('contacto.html','Contacto. Marketolder, Braga','Fale comigo por WhatsApp, telefone ou e-mail, ou deixe um recado. Respondo em 24 horas.','serv',f'''{CAB('contacto.html')}
<div class="pano t-marinho" style="--t:url(marinho.webp)"><h1 data-b="g"><i>Contacto</i></h1><p data-b="p"><i>Diga-me o que faz e onde<br>perde mais tempo.<br>Respondo em 24 horas.</i></p></div>
<main style="--p:#1F2D50"><div class="duas"><div><dl class="ct"><div><dt>WhatsApp e telefone</dt><dd><a href="{WA}" target="_blank" rel="noopener">913 499 910</a></dd></div><div><dt>E-mail</dt><dd><a href="mailto:ola@marketolder.pt">ola@marketolder.pt</a></dd></div><div><dt>Onde estou</dt><dd>Braga</dd></div></dl></div>
<form id="rec" action="https://api.web3forms.com/submit" method="POST" novalidate><input type="hidden" name="access_key" value="467553e6-2d9a-46cf-b9c1-a9fa7a4d4eaa"><input type="hidden" name="subject" value="Novo recado pelo site"><input type="hidden" name="from_name" value="Site Marketolder"><input type="hidden" name="redirect" value="https://marketolder.pt/contacto.html#enviado"><div class="mel" aria-hidden="true"><label for="botcheck">Não preencher<input id="botcheck" name="botcheck" tabindex="-1" autocomplete="off"></label></div>
<h2>Deixe-me um recado</h2><label for="r-n">O seu nome<input id="r-n" name="Nome" autocomplete="name" maxlength="60" required></label><label for="r-b">O seu negócio<input id="r-b" name="Negócio" maxlength="80"></label><label for="r-c">Telemóvel ou e-mail, para lhe responder<input id="r-c" name="Contacto" maxlength="90" required></label><label for="r-s">O que precisa<select id="r-s" name="Serviço">{''.join(f'<option>{x[0]}</option>' for x in S)}<option>Ainda não sei</option></select></label><label for="r-m">O que lhe rouba tempo, ou o que lhe falta<textarea id="r-m" name="Mensagem" rows="4" maxlength="900"></textarea></label>
<div id="r-av" class="av" role="alert" tabindex="-1" hidden><p>O envio falhou, mas o recado não se perdeu. Mande-o por aqui, já está escrito:</p><a id="r-wa" href="{WA}" target="_blank" rel="noopener">Enviar pelo WhatsApp</a></div>
<button id="r-ok">Enviar recado</button><p class="fic">Os seus dados servem apenas para lhe responder.</p></form><div id="r-fim" tabindex="-1" hidden><h2>Recado enviado</h2><p class="oq">Obrigado. Respondo em 24 horas.</p></div></div></main>
<footer><p class="pe" style="border:0;text-align:center">Marketolder. Feito à medida para pequenos negócios.</p></footer>''','','<script src="'+V('contacto.js')+'"></script>')

# enderecos antigos
for velho,novo in dict(servicos='marketing.html',ferramentas='./',abordagem='sobre.html',pedido='contacto.html').items():
    al=BASE+(novo if novo!='./' else '')
    open(velho+'.html','w',encoding='utf-8').write(f'''<!DOCTYPE html>
<html lang="pt-PT"><head><meta charset="utf-8"><title>Marketolder</title><link rel="canonical" href="{al}">
<script>location.replace('{novo}'+location.hash)</script><meta http-equiv="refresh" content="0;url={novo}"></head>
<body><p>Esta página mudou de sítio: <a href="{novo}">continuar para a página nova</a>.</p></body></html>
''')
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{BASE}{p}</loc></url>\n' for p in ['']+[x[1]+'.html' for x in S]+['sobre.html','contacto.html'])+'</urlset>\n')
