# Briefing — site marketolder.pt

Este repositório é o site da **Marketolder**, uma marca de serviços de marketing para pequenos negócios. Objetivo desta fase: reconstruir o site atual (`index.html`, um rascunho) como um site **premium**, memorável, com fator "uau", rápido e que converte. O dono da marca é exigente com o design: prefere poucas coisas muito bem feitas a muitas coisas médias.

## Regras inegociáveis
- **Português de Portugal** (nunca do Brasil). Trata-se o visitante por **"você"**.
- **Sem imagens geradas por IA** e sem nada que possa receber etiqueta de IA. Usar só tipografia, formas desenhadas em código (SVG/CSS) ou fotografias reais fornecidas pelo dono.
- **Sem números, estatísticas ou testemunhos inventados.** Se faltar um dado real, deixar um marcador `<!-- TODO: número real -->` e avisar.
- **Não ativar o GitHub Pages nem ligar o domínio** sem aprovação explícita do dono. Trabalhar, fazer commits e mostrar pré-visualizações; publicar só depois de "aprovado".
- **Fundador com cara (decisão do dono, 15 nov 2026):** o dono passou a querer dar a cara. A página Sobre tem a secção "Quem está por trás", com retrato real (`assets/fundador.jpg`/`.webp`) e o nome Luís Torres. Só fotografias reais dele, nunca geradas por IA, e nunca a simular reuniões que não aconteceram. Substitui a regra anterior "só empresa".

## Marca
- **Nome:** Marketolder (escreve-se assim, sem H). No logótipo, em maiúsculas espaçadas: MARKETOLDER.
- **Assinatura (desde 20 dez 2026):** "Feito à medida para pequenos negócios" (substitui "Marketing para pequenos negócios").
- **Proposta de valor:** "Feito à medida do seu negócio." Antes de propor seja o que for, ver como o negócio trabalha; depois fazer o que falta (presença online, imagem ou uma ferramenta à medida). Na página inicial fala o Luís, na 1.ª pessoa.
- Não mostrar no site o caso da ferramenta feita para um cliente (nem anonimizado) até o dono decidir.
- **Posicionamento (indicação do dono):** **autenticidade**. Não somos "virais" nem caçadores de tendências: cada marca é única, tem o seu ADN, e o nosso trabalho é trabalhar a sua identidade e promover a sua autenticidade, porque é isso que liga as pessoas às marcas.
- **Personalidade:** sóbria, competente, próxima, sólida. Estilo **Old Money**: elegância discreta, nada de espalhafato, nada de "growth hacking", nada de emojis.

### Símbolo: "o leque"
Cinco feixes de pontas redondas que nascem de um ponto, abertos em leque para cima. O feixe central é **camel**, os outros na cor principal. Significado público: a presença do negócio a irradiar; o feixe central é o cliente, sempre ao centro e em destaque.

Geometria (viewBox `-170 -100 340 190`): para cada ângulo em [-64, -32, 0, 32, 64] graus, uma linha de raio 50 a raio 150 a partir do ponto (0, 70), `stroke-width 26`, `stroke-linecap round`. Ficheiros prontos em `assets/` (SVG e PNG transparentes, versões verde e marfim, vertical, horizontal e símbolo).

### Linha visual "Papel de carta" (escolhida pelo dono a 20 dez 2026; substitui a anterior)
O dono achava que o site "parecia feito por IA". Evitar: fundo marfim + serifa de destaque + camel; títulos com a 2.ª metade em itálico ou noutra cor; rótulos pequenos em maiúsculas espaçadas; numeração decorativa (I, II, 01); três cartões iguais; brilho atrás do topo; animação a subir em cada secção; travessões; botões genéricos como "Marcar uma conversa".

| Nome | HEX | Uso |
|---|---|---|
| Verde Inglês | `#1E3A2F` | principal: cabeçalho, menu, topo das páginas, blocos |
| Papel | `#F7F5F0` | fundos claros |
| Amarelo da seta | `#E3B21B` | acento: "à medida" no título, sublinhados das ligações, botão do plano destacado. Só sobre verde ou como sublinhado |
| Granito | `#E9E7E2` | fundo de secção pontual |
| Tinta | `#1B1B18` | texto |
| Camel | `#B08D57` | só no feixe central do símbolo |

- **Títulos:** Young Serif (400, direita, nunca itálico). **Texto:** Libre Franklin (300 a 700). **Nome no logótipo e legendas:** Libre Caslon Text, maiúsculas espaçadas só no logótipo. Fontes em `assets/fonts`.
- **Imagem:** a fotografia real do marco do Caminho de Santiago (granito, vieira em azulejo, seta amarela), de banco de imagens com licença, sem crédito (decisão do dono). No topo aparece como uma prova impressa, ligeiramente inclinada, com a legenda "Caminho de Santiago. Daqui nasceu o símbolo."
- **Chamada à ação:** sem botão no topo; uma linha sublinhada a amarelo, "Mande-me uma mensagem pelo WhatsApp.", com "Quem responde sou eu, o Luís." por baixo.
- Sem animações de entrada. Os estilos da linha nova estão no fim de `assets/estilo.css`.

### Tom de voz
Fala como um bom alfaiate: sabe muito, explica pouco e com precisão. Diretos, calmos, concretos, educados, confiantes sem arrogância. Exemplo bom: "Em quatro semanas, o seu restaurante passa a aparecer no Google com fotos, horário e avaliações." Exemplo a evitar: "BOMBA!! Vamos levar o teu negócio para o próximo nível!!!"

## Público
Donos de pequenos negócios locais (cafés, restaurantes, cabeleireiros, oficinas, clínicas, lojas), sobretudo na zona de Braga, com presença digital fraca ou inexistente. Visitam o site no **telemóvel**. Não são técnicos: tudo tem de ser claro em segundos.

## Argumento de credibilidade
O fundador é licenciado em Marketing, recebeu **prémios de mérito como melhor aluno do curso** e tem **mais de 200 horas de formação em marketing digital**. Usar na secção "Sobre" (desde 15 nov 2026 com nome e retrato real do fundador). (Indicação do dono: não falar em "duas bolsas de excelência".)

## Preços (definidos pelo dono, usar exatamente estes)
**Arranque, pagamento único, 150 €:** ficha Google criada e otimizada, criação de redes sociais (Instagram, Facebook e TikTok), logótipo, animação do logótipo, guia de identidade visual, registo do domínio em nome do cliente se aplicável (só o custo anual do domínio fica a cargo do cliente), primeira publicação.

**Mensalidades**
- **Presença, 100 €/mês:** 1 publicação por semana, design com a marca do cliente, agendamento nas redes.
- **Presença+, 150 €/mês (o pacote a destacar):** 1 publicação por semana, gestão da ficha Google (fotos, horários, novidades), resposta a avaliações, relatório mensal simples.
- **Crescimento, 250 €/mês:** 2 publicações por semana com vídeo, tudo do Presença+, e-mail marketing mensal, gestão de anúncios Meta e Google, agendamento online incluído (o orçamento dos anúncios é pago pelo cliente diretamente às plataformas).

**Extras, à medida**
- Site de uma página: 250 €
- Site até 5 páginas: 400 €
- Loja online: desde 900 €
- Manutenção de site: desde 15 €/mês
- Kit de avaliações Google (QR): 30 €
- Menu digital com QR: 25 €
- WhatsApp Business configurado: 30 €
- Newsletter mensal: 20 €/mês

**Ferramentas para o seu negócio (página `ferramentas.html`, desde 4 dez 2026)**
- Software de orçamentos / ferramenta à medida: desde 250 € + mensalidade desde 25 € (decisão do dono, 20 dez 2026; substitui "desde 150 € + 25 €/mês")
- Agendamento online: 50 € (configuração) + 20 €/mês; incluído no Crescimento (decisão do dono, 13 nov 2026; ferramenta própria a construir quando houver o primeiro pedido)
- Outra ferramenta à medida: proposta sem compromisso
- A página tem uma demonstração a funcionar (`assets/orcamento.js`) com a **Três Anéis**, carpintaria fictícia do Reel do logótipo: manter sempre "Exemplo ilustrativo" e a nota de empresa e preços fictícios.
- Regra interna do dono: as ferramentas só se vendem a quem tem um plano mensal de marketing, mas isto **não se escreve no site** (nem o contrário: não dizer que se podem pedir sem plano).


Domínio e alojamento, quando necessários, ficam em nome e a cargo do cliente; o registo do domínio é feito por nós no Arranque (decisão do dono, 14 nov 2026). **IVA:** decisão do dono (7 nov 2026): manter os preços como estão, sem referência ao IVA.

## Estrutura
O site tem várias páginas (decisão do dono): `index.html` (página inicial, com todas as secções abaixo em versão resumida e ligações "Saber mais"), `abordagem.html`, `servicos.html`, `ferramentas.html`, `sobre.html` e `pedido.html` (contacto: formulário). Os separadores por baixo do topo são o menu do site, iguais em todas as páginas. Estilos e código partilhados em `assets/estilo.css` e `assets/site.js`; `tools/paginas.py` gera as páginas interiores a partir de `tools/base-inicio.html` (a página inicial antiga, que guarda os blocos de serviços, ADN e selos) e de `tools/partes.py`. A página inicial (`index.html`) é escrita à mão.

### Secções da página inicial
1. **Topo:** símbolo animado + "O seu negócio, encontrado." + subtítulo + botões "Começar por 150 €" e "Ver serviços".
2. **O problema:** "Se não está no Google, não existe." Mapa e confiança: fotos, horário, avaliações.
2b. **Autenticidade:** "Não há duas marcas iguais." ADN de cada negócio, três princípios (identidade antes de tendências, feito à medida, ligação verdadeira), cinco leques diferentes com o feixe camel sempre ao centro.
3. **Serviços:** Arranque + 3 mensalidades (Presença+ destacado) + extras.
4. **Como funciona:** Conversa e diagnóstico → Arranque → Acompanhamento (pode parar quando quiser).
5. **Resultados em números:** **sem nomes de clientes** e **sem totais de seguidores**. Números reais, tirados do Meta Business Suite pelo dono a 7 nov 2026 (últimos 30 dias, 8/10–6/11/2026, 3 marcas). Mostrar a secção (retirar `hidden`) com estes três valores e esta redação:
   - **12,6%** · "Taxa de interação média nas redes sociais" (redação pedida pelo dono) (média das 3 marcas: 13,9%, 4,6% e 19,2%; interações ÷ alcance).
   - **7×** · "Alcance para lá dos seguidores, sem anúncios" (7 700 pessoas alcançadas organicamente por páginas com cerca de 1 000 seguidores).
   - **1 € = 505 pessoas** · "Por cada euro investido em anúncios pagos". **Não detalhar a campanha** (nada de "um anúncio de 18 € chegou a 9 100 pessoas"): indicação do dono, porque há campanhas com resultados diferentes. Origem interna: anúncio de 18 € com 9 100 pessoas alcançadas, out–nov 2026.
   - Reforçar que são números reais (indicação do dono): selo "Dados reais" e nota "Últimos 30 dias das marcas que acompanhamos, retirados do Meta Business Suite."
   - **NÃO usar crescimento de seguidores** (valores fracos, +1% a +3%). Esse lugar passa a ser o "1 € = 505 pessoas".
6. **Sobre:** marketing feito por quem o estudou a sério (licenciatura, prémios de mérito como melhor aluno, mais de 200 horas de formação em marketing digital).
7. **Contacto:** "Vamos pôr o seu negócio no mapa?" + botão para o formulário (`pedido.html`), ola@marketolder.pt, telefone **+351 913 499 910** e WhatsApp (mesmo número; por agora é o número pessoal do dono, que o pode trocar mais tarde por um número da empresa). Promessa: resposta em 24 horas com o que vimos online, sem compromisso.
8. **Rodapé:** símbolo, Braga · Portugal, e-mail, telefone, WhatsApp, ©.

## Fator "uau" (prioridade)
- **Animação do leque no topo:** o feixe central dourado dispara primeiro, os outros abrem-se em leque um a um com ligeiro "overshoot", e um brilho camel suave cresce por trás, como um nascer do sol. Depois, o nome surge com o espaçamento das letras a fechar.
- Revelações suaves ao fazer scroll, discretas e elegantes, nada de saltos.
- Respeitar `prefers-reduced-motion`.
- Pormenores de qualidade: tipografia grande e bem espaçada, ritmo vertical generoso, fios finos camel como separadores.

## Técnica
- Site estático (HTML, CSS e JS simples, sem frameworks pesados), alojado no **GitHub Pages** deste repositório; domínio **marketolder.pt** (DNS na Amen, tratado à parte).
- Mobile-first, rápido (Lighthouse 95+), acessível (contraste AA, navegação por teclado, `alt` nos elementos).
- SEO local: `title` e `description` em PT-PT, Open Graph com imagem de partilha (feita em SVG/PNG com a marca), dados estruturados `LocalBusiness`/`ProfessionalService` com área de serviço Braga.
- Formulário (`pedido.html`): envio pelo **Web3Forms** (chave pública em `WEB3FORMS_CHAVE` e no campo `access_key`; os pedidos chegam ao e-mail associado à chave). Se o envio falhar ou demorar mais de 10 s, o formulário oferece "Enviar este pedido pelo WhatsApp" com o pedido escrito. O FormSubmit foi abandonado (servidor em baixo, erro 522, nov 2026).
- Favicon a partir do símbolo (`assets/marketolder-simbolo-verde.svg`).
- Ficheiro `CNAME` com `marketolder.pt` só quando o dono aprovar a publicação.

## Processo
1. Propor a direção visual e mostrar uma pré-visualização (capturas em desktop e telemóvel) antes de polir.
2. Iterar com o dono secção a secção.
3. Só depois do "aprovado": criar `CNAME`, ativar o GitHub Pages e indicar os registos DNS a configurar na Amen.
