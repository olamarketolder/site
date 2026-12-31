# Briefing — site marketolder.pt

Este repositório é o site da **Marketolder**, uma marca de serviços de marketing para pequenos negócios. Objetivo desta fase: reconstruir o site atual como um site **premium**, memorável, com fator "uau", rápido e que converte. O dono da marca é exigente com o design: prefere poucas coisas muito bem feitas a muitas coisas médias.

## Regras inegociáveis
- **Português de Portugal** (nunca do Brasil). Trata-se o visitante por **"você"**.
- **Sem imagens geradas por IA** e sem nada que possa receber etiqueta de IA. Usar só tipografia, formas desenhadas em código (SVG/CSS) ou fotografias reais fornecidas pelo dono.
- **Sem números, estatísticas ou testemunhos inventados.** Se faltar um dado real, deixar um marcador `<!-- TODO: número real -->` e avisar.
- **O site está no ar: juntar à `main` publica.** Mostrar sempre uma pré-visualização e publicar só depois do "aprovado" explícito do dono.
- **Fundador com cara (decisão do dono, 15 nov 2026):** o dono passou a querer dar a cara. A página Sobre tem a secção "Quem está por trás", com retrato real (`assets/fundador.jpg`/`.webp`) e o nome Luís Torres. Só fotografias reais dele, nunca geradas por IA, e nunca a simular reuniões que não aconteceram. Substitui a regra anterior "só empresa".

## Marca
- **Nome:** Marketolder (escreve-se assim, sem H). No logótipo, em maiúsculas espaçadas: MARKETOLDER.
- **Assinatura (desde 20 dez 2026):** "Feito à medida para pequenos negócios" (substitui "Marketing para pequenos negócios").
- **O que somos (decisão do dono, 31 dez 2026):** o serviço principal são **soluções à medida** que poupam tempo ao cliente (orçamentos, encomendas, marcações, preparação de obra, o que fizer falta). **O marketing é um dos serviços, não o principal,** mas continua a ser a porta de entrada: tem de se encontrar logo no topo. Explica-se sempre com exemplos concretos, nunca com "soluções personalizadas" em abstrato.
- Fala o Luís, na 1.ª pessoa do singular, em todo o site.
- **Pagamento das ferramentas (sempre igual):** um valor de criação e uma mensalidade (manutenção, atualizações e apoio). Ficam alojadas em marketolder.pt e o cliente entra com um código. **Não prometer no site que o acesso é seguro ou privado** enquanto o código for verificado só no navegador.
- Não mostrar no site o caso da ferramenta feita para um cliente (nem anonimizado) até o dono decidir.
- **Posicionamento (indicação do dono):** **autenticidade**. Não somos "virais" nem caçadores de tendências: cada marca é única, tem o seu ADN, e o nosso trabalho é trabalhar a sua identidade e promover a sua autenticidade, porque é isso que liga as pessoas às marcas.
- **Personalidade:** sóbria, competente, próxima, sólida. Estilo **Old Money**: elegância discreta, nada de espalhafato, nada de "growth hacking", nada de emojis.

### Símbolo: "o leque"
Cinco feixes de pontas redondas que nascem de um ponto, abertos em leque para cima. O feixe central é **camel**, os outros na cor principal. Significado público: a presença do negócio a irradiar; o feixe central é o cliente, sempre ao centro e em destaque.

Geometria (viewBox `-170 -100 340 190`): para cada ângulo em [-64, -32, 0, 32, 64] graus, uma linha de raio 50 a raio 150 a partir do ponto (0, 70), `stroke-width 26`, `stroke-linecap round`. Ficheiros prontos em `assets/` (SVG e PNG transparentes, versões verde e marfim, vertical, horizontal e símbolo).

### Linha visual "Mostruário bordado" (aprovada pelo dono a 31 dez 2026; substitui a "Papel de carta")
A página inicial é um mostruário de alfaiate: cada serviço é um tecido estendido pela página, com o nome **bordado no próprio tecido**. A página de cada serviço usa o mesmo tecido.
- **Tecidos** minimalistas, tom sobre tom, sem riscas marcadas. Verde: Marketing. Camel: Orçamentos. Bordeaux: Encomendas. Azul-marinho: Marcações. Azeitona: Preparação de obra. Flanela cinzenta: Feito à sua medida.
- **Bordado:** todo o texto sobre tecido é bordado, também o pequeno. A linha borda um serviço de cada vez, de cima para baixo, começando pelo Marketing. No logótipo só se mexe o feixe amarelo, que encaixa no lugar. Respeita `prefers-reduced-motion`.
- **Fita métrica** de alfaiate como sinal de "à medida". Sem agulha.
- **Rejeitado pelo dono:** panos em 3D, agulha, nome fora do tecido ou sobre etiqueta clara, fundo claro atrás dos tecidos, padrões vistosos, tudo a bordar ao mesmo tempo ("old money não é folclore").
- **Continua a evitar-se o "ar de IA":** marfim com serifa itálica e camel, rótulos em maiúsculas espaçadas, numeração decorativa, três cartões iguais, brilhos, secções a subir, travessões, botões genéricos.
- **Fontes** (`assets/fonts`): Young Serif (títulos), Libre Franklin (texto), Libre Caslon Text (logótipo e bordado). Cores: Verde Inglês `#1E3A2F`, amarelo `#E3B21B`.
- Fotografia real de alfaiate no topo da página inicial (Salvador Godoy, Unsplash, licença gratuita).
- Fotografia real do marco do Caminho de Santiago (origem do símbolo) e retrato do Luís só na página Sobre. Negócios e preços dos exemplos são inventados e isso está dito nas páginas.

### Tom de voz
Fala como um bom alfaiate: sabe muito, explica pouco e com precisão. Diretos, calmos, concretos, educados, confiantes sem arrogância. Exemplo bom: "Em quatro semanas, o seu restaurante passa a aparecer no Google com fotos, horário e avaliações." Exemplo a evitar: "BOMBA!! Vamos levar o teu negócio para o próximo nível!!!"

## Público
Donos de pequenos negócios locais (cafés, restaurantes, cabeleireiros, oficinas, clínicas, lojas), sobretudo na zona de Braga, com presença digital fraca ou inexistente. Visitam o site no **telemóvel**. Não são técnicos: tudo tem de ser claro em segundos.

## Argumento de credibilidade
O fundador é licenciado em Marketing, recebeu **prémios de mérito como melhor aluno do curso** e tem **mais de 200 horas de formação em marketing digital**. Usar na secção "Sobre" (desde 15 nov 2026 com nome e retrato real do fundador). Pode dizer-se também que teve duas bolsas de excelência (decisão do dono, 31 dez 2026, substitui a indicação anterior).

## Preços (definidos pelo dono, usar exatamente estes)
**Arranque, pagamento único, 150 €:** ficha Google criada e otimizada, criação de redes sociais (Instagram, Facebook e TikTok), logótipo, animação do logótipo, guia de identidade visual, registo do domínio em nome do cliente se aplicável (só o custo anual do domínio fica a cargo do cliente), primeira publicação.

**Mensalidades**
- **Presença, 100 €/mês:** 1 publicação por semana, design com a marca do cliente, agendamento nas redes.
- **Presença+, 150 €/mês (o pacote a destacar):** 1 publicação por semana, gestão da ficha Google (fotos, horários, novidades), resposta a avaliações, relatório mensal simples.
- **Crescimento, 250 €/mês:** 2 publicações por semana com vídeo, tudo do Presença+, e-mail marketing mensal, gestão de anúncios (o orçamento dos anúncios é pago pelo cliente diretamente às plataformas).

Decidido pelo dono (31 dez 2026): **Presença+ tem 1 vídeo por mês; Crescimento tem 1 vídeo por semana** (uma das 2 publicações); os anúncios são no Meta **ou** no Google, onde fizer mais sentido.

**Reportagem no local (pedido do dono, 31 dez 2026):** ele vai ao negócio fotografar e filmar; é o que o distingue, por isso tem destaque na página de Marketing. No site valoriza-se a ida ao local **sem falar de IA**. **Não se vende à parte** (decisão do dono, 31 dez 2026): só incluída no Presença+ e no Crescimento, sem preço próprio nem opção no formulário. No Crescimento ele vai ao cliente todos os meses. Por agora só texto, sem fotografia.

**Sites e pequenas ajudas** (todas na página de Marketing, decisão do dono, 31 dez 2026)
- Site de uma página: 250 €
- Site até 5 páginas: 400 €
- Loja online: desde 900 €
- Manutenção de site: desde 15 €/mês
- Kit de avaliações Google (QR): 30 €
- Menu digital com QR: 25 €
- WhatsApp Business configurado: 30 €
- Newsletter mensal: 20 €/mês

**Ferramentas para o seu negócio (página uma por serviço)**
- O dono quer um preço "desde" em tudo (31 dez 2026). **Valores decididos pelo dono:** todas as ferramentas, sem exceção, desde 250 € de criação + 25 €/mês. Junto de cada preço, dizer que a criação se paga uma só vez.
- O antigo "Agendamento online" (50 € + 20 €/mês) acabou e saiu também do plano Crescimento (decisão do dono, 31 dez 2026). **A página de Marketing só tem marketing:** nada de ferramentas lá.
- Os exemplos funcionam na página (`assets/exemplos.js`) e dizem sempre que a empresa e os preços são fictícios.
- Regra interna do dono: as ferramentas só se vendem a quem tem um plano mensal de marketing, mas isto **não se escreve no site** (nem o contrário: não dizer que se podem pedir sem plano).


Domínio e alojamento, quando necessários, ficam em nome e a cargo do cliente; o registo do domínio é feito por nós no Arranque (decisão do dono, 14 nov 2026). **IVA:** decisão do dono (7 nov 2026): manter os preços como estão, sem referência ao IVA.

## Estrutura
Início, Serviços, Sobre e Contacto. `index.html` (mostruário), uma página por serviço (`marketing.html`, `orcamentos.html`, `encomendas.html`, `marcacoes.html`, `obra.html`, `medida.html`), `sobre.html` e `contacto.html`. O Marketing vem sempre em primeiro. "Feito à sua medida" é para o que não está previsto. Tudo simples: exemplo e preço dentro da página de cada serviço, sem tabela de preços de ferramentas.

`servicos.html`, `ferramentas.html`, `abordagem.html` e `pedido.html` são endereços antigos e só reencaminham. `propostas-ftl/` é a ferramenta de um cliente: não mexer.

**As páginas são geradas:** alterar `tools/gera.py` e correr `python3 tools/gera.py`; nunca editar o HTML à mão. Texto novo sobre tecido exige gerar os pontos do bordado: `python3 tools/borda.py tools/libre-caslon-text.ttf .05 .004` (precisa de scikit-image e scipy) e voltar a correr `gera.py`. `tools/tecidos.py` desenha os tecidos. Estilos em `assets/casa.css` e `assets/exemplos.css`; código em `assets/bordado.js`, `exemplos.js` e `contacto.js`.

Números de resultados (fora do site desde 20 dez 2026; se voltarem, só na página de Marketing): 12,6% de taxa de interação média, 7× de alcance para lá dos seguidores, 1 € = 505 pessoas (Meta Business Suite, 8/10 a 6/11/2026, 3 marcas). Sem nomes de clientes, sem totais nem crescimento de seguidores, sem detalhar campanhas.

## Técnica
- Site estático (HTML, CSS e JS simples, sem frameworks pesados), alojado no **GitHub Pages** deste repositório; domínio **marketolder.pt** (DNS na Amen, tratado à parte).
- Mobile-first, rápido (Lighthouse 95+), acessível (contraste AA, navegação por teclado, `alt` nos elementos).
- SEO local: `title` e `description` em PT-PT, Open Graph com imagem de partilha (feita em SVG/PNG com a marca), dados estruturados `LocalBusiness`/`ProfessionalService` com área de serviço Braga.
- Formulário (`contacto.html`): envio pelo **Web3Forms** (chave pública no campo `access_key`; os pedidos chegam ao e-mail associado à chave). Se o envio falhar ou demorar mais de 10 s, o formulário oferece "Enviar pelo WhatsApp" com o recado escrito. O FormSubmit foi abandonado (servidor em baixo, erro 522, nov 2026).
- Favicon a partir do símbolo (`assets/marketolder-simbolo-verde.svg`).

## Processo
1. Propor a direção visual e mostrar uma pré-visualização (capturas em desktop e telemóvel) antes de polir.
2. Iterar com o dono secção a secção.
3. Só depois do "aprovado": juntar à `main`.
