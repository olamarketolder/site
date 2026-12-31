"""Gera servicos.html, ferramentas.html, abordagem.html e sobre.html a partir de index.html e de tools/partes.py.
Correr na raiz do repositório: python3 tools/paginas.py
Atenção: reescreve essas quatro páginas por inteiro (alterações feitas à mão nelas perdem-se)."""
import sys,re
sys.path.insert(0,__import__('os').path.dirname(__file__))
from partes import *
idx=open(__import__('os').path.join(__import__('os').path.dirname(__file__),'base-inicio.html'),encoding='utf-8').read()
def corta(ini,fim,incl_fim=True):
    a=idx.index(ini); b=idx.index(fim,a)+(len(fim) if incl_fim else 0); return idx[a:b]

def topo_pg(rot,h1,lead):
    return f'''<header class="pg-topo">
  <div class="w">
    <p class="migalhas"><a href="./">Início</a> <span aria-hidden="true">/</span> {rot}</p>
    <p class="rot">{rot}</p>
    <h1>{h1}</h1>
    <p class="lead">{lead}</p>
  </div>
</header>
'''
def pagina(nome,titulo,desc,url,atual,rot,h1,lead,corpo,css='',js=''):
    html=(head(titulo,desc,url,css)+'<body class="so-pg">\n<script>document.documentElement.classList.add(\'js\')</script>\n\n'
          +SIMBOLO+'\n'+cabecalho()+'\n'+topo_pg(rot,h1,lead)+'\n'+separadores(atual)+'\n<main id="conteudo">\n\n'+corpo+'\n'+CTA+'\n</main>\n\n'+RODAPE+'\n'+js+FIM)
    open(nome,'w',encoding='utf-8').write(html)

# ---------- SERVIÇOS ----------
arranque=corta('<div class="arranque rv">','</div>\n    </div>')
arranque=arranque.replace('<div><p class="tag">Pagamento único</p><h3>Arranque</h3></div>',
  '<div><p class="tag">Pagamento único</p><h3>Arranque</h3><p class="para">Para quem está a começar, ou nunca tratou da presença online.</p></div>')
planos=corta('<div class="planos">','</article>\n    </div>')
for h,frase in [('<h3 id="p1">Presença</h3>','Para manter as redes vivas, todas as semanas.'),
                ('<h3 id="p2">Presença+</h3>','Para ser encontrado e bem avaliado no Google.'),
                ('<h3 id="p3">Crescimento</h3>','Para chegar a quem ainda não o conhece.')]:
    assert h in planos; planos=planos.replace(h,h+f'\n        <p class="para">{frase}</p>')
nota=corta('<p class="nota rv">','</p>')
sites="""<div class="extras-t"><h3 id="t-sites">Sites</h3><p>O domínio e o alojamento ficam em seu nome.</p></div>
    <ul class="carta">
      <li><a href="pedido.html#site-1"><span>Site de uma página</span><b>250 €</b></a></li>
      <li><a href="pedido.html#site-5"><span>Site até 5 páginas</span><b>400 €</b></a></li>
      <li><a href="pedido.html#loja"><span>Loja online</span><b>desde 900 €</b></a></li>
      <li><a href="pedido.html#manutencao"><span>Manutenção de site</span><b>desde 15 €/mês</b></a></li>
    </ul>"""
extras="""<div class="extras-t"><h3>Pequenas ajudas</h3><p>Para juntar a qualquer plano, ou à parte.</p></div>
    <ul class="carta">
      <li><a href="pedido.html#kit-avaliacoes"><span>Kit de avaliações Google (QR)</span><b>30 €</b></a></li>
      <li><a href="pedido.html#menu-qr"><span>Menu digital com QR</span><b>25 €</b></a></li>
      <li><a href="pedido.html#whatsapp"><span>WhatsApp Business configurado</span><b>30 €</b></a></li>
      <li><a href="pedido.html#newsletter"><span>Newsletter mensal</span><b>20 €/mês</b></a></li>
    </ul>"""
servicos=f'''<section aria-labelledby="t-planos">
  <div class="w">
    <h2 id="t-planos" class="so-leitor">Planos e preços</h2>
    {arranque}

    {planos}
    <!-- Não indicar "com/sem IVA" até o dono confirmar. -->
    {nota}
  </div>
</section>

<section class="verde" id="reportagem" aria-labelledby="t-rep">
  <div class="w rep">
    <div>
      <h2 id="t-rep">Vou ao seu negócio fotografar e filmar</h2>
      <p>Ninguém escolhe uma oficina ou um restaurante por uma imagem igual a todas as outras. As pessoas querem ver a sua casa, as suas mãos e quem as vai atender.</p>
      <p>Por isso vou aí, num dia normal de trabalho, e mostro o que se faz de verdade. Faz parte dos planos Presença+ e Crescimento, e também se pode pedir à parte.</p>
      <p class="preco-s"><b>Desde 120 €</b> <span>uma reportagem, à parte</span></p>
      <a class="ms" href="pedido.html#reportagem">Pedir uma reportagem</a>
    </div>
    <div class="retalho tecido" role="img" aria-label="Papelinho com o plano de uma reportagem: filmar a soldadura, retrato da equipa, a fachada e as mãos a trabalhar.">
      <div class="papel m3 linhas"><p>Quinta, 10h, serralharia<br>filmar a soldadura<br>retrato da equipa<br>fachada, com boa luz<br>as mãos a trabalhar!</p></div>
    </div>
  </div>
</section>

<section aria-labelledby="t-sites">
  <div class="w">

    {sites}

    {extras}
  </div>
</section>

<hr class="fio">

<section aria-labelledby="t-faq">
  <div class="w duas">
    <div class="cab rv">
      <p class="rot">Dúvidas frequentes</p>
      <h2 id="t-faq">Antes de <em>começar.</em></h2>
      <p class="lead">Se a sua pergunta não estiver aqui, escreva-me. Respondo em 24 horas.</p>
    </div>
    <div class="faq rv">
      <details><summary>Fico preso a um contrato?</summary><p>Não. Pode parar o acompanhamento mensal quando quiser.</p></details>
      <details><summary>Quem paga os anúncios?</summary><p>No plano Crescimento, trato eu dos anúncios, no Meta (Instagram e Facebook) ou no Google, conforme o negócio. O orçamento dos anúncios é pago por si, diretamente às plataformas.</p></details>
      <details><summary>O domínio e o alojamento do site ficam em nome de quem?</summary><p>Sempre em seu nome. Se ainda não tiver domínio, trato do registo no Arranque, sem custo de serviço; só paga o valor anual do domínio (e do alojamento, se tiver site). O site e o domínio são sempre seus.</p></details>
      <details><summary>Não sei que plano escolher. E agora?</summary><p>Peça uma proposta e escolha “Ainda não sei”. Vejo o que já existe online e sugiro o que faz sentido para o seu negócio, sem compromisso.</p></details>
    </div>
  </div>
</section>
'''
pagina('servicos.html','Marketing para pequenos negócios · Marketolder',
  'Arranque por 150 €, mensalidades desde 100 €/mês e extras à medida: ficha Google, redes sociais, identidade visual, sites e lojas online para pequenos negócios em Braga.',
  'servicos.html','servicos','Marketing','Quando o que falta são clientes.',
  'O marketing é um dos serviços que faço. Um arranque para pôr tudo de pé e, se quiser, um acompanhamento todos os meses, ao ritmo do seu negócio.',servicos)

# ---------- SOBRE ----------
selos=corta('<ul class="selos rv">','</ul>')
sobre=f'''<section aria-labelledby="t-quem">
  <div class="w duas">
    <div class="cab rv">
      <p class="rot">A Marketolder</p>
      <h2 id="t-quem">O cuidado de uma grande empresa, à medida da sua</h2>
    </div>
    <div class="texto rv">
      <p>A Marketolder faz soluções à medida para pequenos negócios, sobretudo na zona de Braga. Umas vezes é uma ferramenta que poupa horas de papelada, outras é o marketing que traz clientes. Depende do que o negócio precisa.</p>
      <p>Começou pelo marketing. Ao trabalhar de perto com pequenos negócios, percebe-se que muitas vezes o que falta não são clientes, é tempo. As ferramentas à medida nasceram daí.</p>
    </div>
  </div>
</section>

<hr class="fio">

<section class="fundador" aria-labelledby="t-fundador">
  <div class="w">
    <figure class="retrato rv">
      <picture>
        <source srcset="assets/fundador.webp" type="image/webp">
        <img src="assets/fundador.jpg" width="960" height="1200" loading="lazy" decoding="async" alt="Luís Torres, fundador da Marketolder, de blazer escuro, a sorrir">
      </picture>
    </figure>
    <div class="fundador-txt rv">
      <p class="rot">Quem está por trás</p>
      <h2 id="t-fundador">Uma cara conhecida, <em>uma equipa à medida.</em></h2>
      <div class="texto">
        <p>A Marketolder é conduzida por Luís Torres, licenciado em Marketing, em Braga. É o seu ponto de contacto, da primeira conversa ao apoio de todos os meses.</p>
        <p>Quando o trabalho o pede, juntam-se profissionais de confiança, como fotógrafos. Cada negócio tem a equipa de que precisa, nem mais nem menos.</p>
      </div>
      <p class="assina"><span class="nome">Luís Torres</span><span class="cargo">Fundador</span></p>
    </div>
  </div>
</section>

<section class="verde" aria-labelledby="t-formacao">
  <div class="w sobre">
    <div class="rv">
      <p class="rot">Formação</p>
      <h2 id="t-formacao">Uma formação que se nota <em>no trabalho.</em></h2>
    </div>
    {selos}
  </div>
</section>

<section class="h-sec granito" aria-labelledby="t-simbolo">
  <div class="w simb-g">
    <figure class="prova"><img src="assets/marco-prova.jpg" width="665" height="900" loading="lazy" alt="Marco de granito do Caminho de Santiago, com a vieira em azulejo azul e amarelo e uma seta amarela pintada"><figcaption>Caminho de Santiago. Daqui nasceu o símbolo.</figcaption></figure>
    <div>
      <h2 id="t-simbolo">Um símbolo que vem do Caminho</h2>
      <p>Em Braga, quem faz o Caminho de Santiago segue setas amarelas pintadas nos muros e nos marcos de granito. Ninguém se perde.</p>
      <p>O símbolo da Marketolder nasceu dessa seta. Os raios saem todos do mesmo ponto, como na vieira, e o do meio é diferente: é o cliente, sempre ao centro.</p>
    </div>
  </div>
</section>
'''
pagina('sobre.html','Sobre · Marketolder',
  'Ferramentas à medida e marketing para pequenos negócios em Braga. Quem está por trás da Marketolder: Luís Torres, licenciado em Marketing.',
  'sobre.html','sobre','Sobre','Soluções à medida, feitas por quem o ouve.',
  'Uma marca de Braga, para negócios que querem trabalhar melhor e ser bem tratados.',sobre)
# ---------- FERRAMENTAS ----------
fcorpo=open('tools/ferramentas_corpo.html',encoding='utf-8').read()
pagina('ferramentas.html','Ferramentas para o seu negócio · Marketolder',
  'Orçamentos, encomendas, marcações, preparação de obras: ferramentas à medida para pequenos negócios em Braga, desde 250 €. Experimente a demonstração.',
  'ferramentas.html','ferramentas','Ferramentas','Feitas para a sua maneira de trabalhar.',
  'Cada ferramenta resolve uma tarefa que lhe rouba tempo, com os seus preços, os seus nomes e a sua marca. Comece por experimentar esta, de uma carpintaria.',
  fcorpo,css='<link rel="stylesheet" href="assets/ferramentas.css">\n',js='<script src="assets/orcamento.js" defer></script>\n')
print('ok')
