# Gera as páginas do site. Rode: python3 build.py   (edite os textos aqui ou peça ao Claude)
import html
SITE="https://maikelrobert.com.br"
WA="https://wa.me/5541997179238?text=Ol%C3%A1%2C%20Maikel!%20Vim%20pelo%20seu%20site."
MAIL="maikel@brdgcreative.com"
IG="https://instagram.com/eu.sou.maikel"
NAV=[("index.html","Início","/"),("sobre.html","Sobre","/sobre"),("servicos.html","Serviços","/servicos"),("projetos.html","Projetos","/projetos"),("contato.html","Contato","/contato")]

def page(slug,title,desc,body,active):
    nav="".join(f'<a href="{u}"{" aria-current=\"page\"" if u==active else ""}>{n}</a>' for _,n,u in NAV[1:])
    url=SITE+(active if active!="/" else "/")
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/img/hero.jpg">
<meta name="theme-color" content="#0B1F3A">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800&family=Instrument+Sans:wght@400;500;600&display=swap">
<link rel="stylesheet" href="/style.css">
</head>
<body>
<a class="skip" href="#main">Pular para o conteúdo</a>
<header class="top">
  <div class="wrap bar">
    <a class="logo" href="/" aria-label="Maikel Robert, início"><span class="mark">MR</span><span>Maikel Robert</span></a>
    <button class="burger" aria-expanded="false" aria-controls="menu"><span class="sr">Menu</span><i></i><i></i></button>
    <nav id="menu" aria-label="Principal">{nav}<a class="btn btn-sm" href="{WA}">WhatsApp</a></nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer>
  <div class="wrap foot">
    <div><strong>Maikel Robert</strong><p>Publicitário e designer. Marketing, social media e design.</p></div>
    <div class="flinks"><a href="{WA}">WhatsApp</a><a href="mailto:{MAIL}">{MAIL}</a><a href="{IG}" rel="noopener">Instagram</a></div>
    <p class="copy">© <span id="y">2026</span> Maikel Robert</p>
  </div>
</footer>
<script src="/site.js"></script>
</body>
</html>
'''

def cta(t="Vamos tirar sua ideia do papel?",s="Conte rapidamente o que você precisa. Eu respondo com os próximos passos."):
    return f'''<section class="sec cta"><div class="wrap narrow center"><h2>{t}</h2><p class="sub">{s}</p>
<div class="row center-row"><a class="btn" href="{WA}">Chamar no WhatsApp</a><a class="btn btn-out" href="mailto:{MAIL}">Enviar e-mail</a></div></div></section>'''

home=f'''
<section class="hero">
  <div class="hero-img" role="img" aria-label="Mesa de trabalho com monitor mostrando posts e identidade visual, impressora 3D e miniaturas pintadas à mão"></div>
  <div class="wrap hero-in">
    <p class="eyebrow">Publicitário e designer</p>
    <h1>Marketing que se vê.<br>Design que convence.</h1>
    <p class="lead">Social media, identidade visual e conteúdo para marcas que querem ser lembradas — com a mão de quem também constrói as próprias ferramentas.</p>
    <div class="row"><a class="btn" href="/contato">Falar comigo</a><a class="btn btn-out" href="/projetos">Ver projetos</a></div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <h2>O que eu faço</h2>
    <p class="sub">Do planejamento à peça final. Cada projeto é montado sob medida.</p>
    <ul class="cards four">
      <li><h3>Social media</h3><p>Calendário editorial, roteiros, posts e reels com linha de comunicação própria.</p></li>
      <li><h3>Identidade visual</h3><p>Logo, cores, tipografia e um sistema visual que se reconhece em qualquer lugar.</p></li>
      <li><h3>Design gráfico</h3><p>Peças para digital e impressos, sempre na mesma voz da marca.</p></li>
      <li><h3>Estratégia</h3><p>Posicionamento, plano de conteúdo e métricas para saber o que está funcionando.</p></li>
    </ul>
    <p class="more"><a href="/servicos">Ver todos os serviços →</a></p>
  </div>
</section>

<section class="sec alt">
  <div class="wrap">
    <h2>Em construção agora</h2>
    <p class="sub">Além de atender marcas, eu crio os sistemas que usamos no dia a dia.</p>
    <ul class="cards three">
      <li><span class="tag">Agência</span><h3>BRDG Creative</h3><p>Site com painel próprio, páginas de links para clientes, relatório de acessos e conteúdo em português e inglês.</p><a href="https://brdgcreative.com" rel="noopener">brdgcreative.com →</a></li>
      <li><span class="tag">Sinalização digital</span><h3>TelaFlow</h3><p>Painel para publicar vídeos e imagens em TVs de estabelecimentos, com player para Android TV e navegador.</p><a href="/projetos">Saiba mais →</a></li>
      <li><span class="tag">Ferramenta de design</span><h3>Estúdio</h3><p>Editor de design no navegador para criar peças rápido, direto do computador ou do celular.</p><a href="/projetos">Saiba mais →</a></li>
    </ul>
  </div>
</section>

<section class="sec">
  <div class="wrap split">
    <div>
      <h2>Do briefing ao post no ar</h2>
      <p class="sub">Um caminho simples, sem surpresa no meio.</p>
    </div>
    <ol class="steps">
      <li><b>Conversa</b><span>Você conta sobre o negócio, o público e o que quer alcançar.</span></li>
      <li><b>Proposta</b><span>Eu mostro o plano, o prazo e o que será entregue, antes de começar.</span></li>
      <li><b>Criação</b><span>Produzo, você aprova e ajustamos até ficar do jeito certo.</span></li>
      <li><b>Acompanhamento</b><span>Olhamos os números e melhoramos o próximo ciclo.</span></li>
    </ol>
  </div>
</section>

<section class="sec alt">
  <div class="wrap split rev">
    <ul class="hobbies">
      <li><b>Impressão 3D</b><span>Imprimo as peças que eu mesmo vou pintar.</span></li>
      <li><b>Pintura de miniaturas</b><span>Ainda aprendendo, e adorando cada pincelada.</span></li>
      <li><b>Futebol e corrida</b><span>No campo, na tela e nos games.</span></li>
    </ul>
    <div>
      <h2>Fora do computador</h2>
      <p class="sub">Gosto de fazer coisas com as mãos. Isso aparece no cuidado com cada detalhe do que eu entrego.</p>
      <p class="more"><a href="/sobre">Conheça minha história →</a></p>
    </div>
  </div>
</section>
{cta()}
'''

sobre=f'''
<section class="page-head"><div class="wrap narrow"><p class="eyebrow">Sobre mim</p><h1>Quem está por trás da marca</h1>
<p class="lead">Sou publicitário e designer. Trabalho com social media, identidade visual e estratégia para negócios que querem aparecer melhor.</p></div></section>
<section class="sec"><div class="wrap narrow prose">
<p>Minha formação é em <strong>Publicidade e Propaganda</strong>, com base sólida em <strong>design</strong>. Isso me permite pensar a estratégia e também executar a peça: do roteiro do reel ao layout final.</p>
<p>Acredito que marca boa é a que se reconhece sem precisar de assinatura. Por isso gosto de construir um sistema visual completo e uma linha de comunicação clara, em vez de posts soltos.</p>
<p>Também crio minhas próprias ferramentas. A <a href="/projetos">BRDG Creative</a>, o <a href="/projetos">TelaFlow</a> e o <a href="/projetos">Estúdio</a> nasceram da vontade de resolver problemas reais do meu trabalho, e hoje fazem parte do que eu posso oferecer aos clientes.</p>
<h2>O que me move</h2>
<ul class="list">
<li>Clareza: dizer o que a marca faz de um jeito que qualquer pessoa entende.</li>
<li>Consistência: cada peça reforça a anterior.</li>
<li>Entrega combinada: prazo e escopo definidos antes de começar.</li>
</ul>
<h2>Fora do trabalho</h2>
<p>Tenho um hobby de <strong>impressão 3D</strong> e estou começando na <strong>pintura de miniaturas</strong>, pintando as peças que eu mesmo imprimo. Gosto de futebol, sou atleticano de coração, e de jogos de corrida e de futebol. Valorizo o tempo com a família e a fé, que me dão base para o resto.</p>
</div></section>
{cta("Quer conversar sobre o seu projeto?","Me chame e conte o que você tem em mente.")}
'''

servicos=f'''
<section class="page-head"><div class="wrap narrow"><p class="eyebrow">Serviços</p><h1>Como posso ajudar sua marca</h1>
<p class="lead">Escolha um ponto de partida. Cada projeto é montado sob medida, com escopo e prazo combinados antes de começar.</p></div></section>
<section class="sec"><div class="wrap">
<div class="svc">
<article><h2>Social media</h2><p>Gestão e criação de conteúdo para Instagram, TikTok e YouTube.</p><ul class="list"><li>Calendário editorial e linha de comunicação</li><li>Roteiros e criação de posts, carrosséis e reels</li><li>Edição de vídeos curtos</li><li>Relatório mensal com o que funcionou</li></ul></article>
<article><h2>Identidade visual</h2><p>Logo e sistema visual para a marca ser reconhecida.</p><ul class="list"><li>Logotipo e variações</li><li>Paleta de cores e tipografia</li><li>Manual de uso da marca</li><li>Modelos de posts e papelaria</li></ul></article>
<article><h2>Design gráfico</h2><p>Peças para digital e impressos.</p><ul class="list"><li>Banners, flyers e cartazes</li><li>Apresentações e materiais comerciais</li><li>Embalagens e etiquetas</li><li>Arquivos prontos para gráfica e para redes</li></ul></article>
<article><h2>Estratégia de marketing</h2><p>Plano, posicionamento e métricas.</p><ul class="list"><li>Diagnóstico da presença atual</li><li>Definição de público e posicionamento</li><li>Plano de conteúdo e campanhas</li><li>Acompanhamento de resultados</li></ul></article>
<article><h2>Sites e páginas de links</h2><p>Presença própria na internet, com painel fácil de editar.</p><ul class="list"><li>Site institucional e landing pages</li><li>Página de links com QR code (estilo Linktree)</li><li>Relatório de acessos e cliques</li><li>Versão em português e inglês</li></ul></article>
<article><h2>Sinalização digital</h2><p>Sua mensagem nas TVs do seu estabelecimento.</p><ul class="list"><li>Painel para publicar vídeos e imagens</li><li>Campanhas com horário e frequência</li><li>Player para Android TV e navegador</li><li>Relatório de exibições</li></ul></article>
</div></div></section>
<section class="sec alt"><div class="wrap narrow"><h2>Perguntas frequentes</h2>
<details open><summary>Como funciona o primeiro contato?</summary><p>Você me conta sobre o projeto pelo WhatsApp ou e-mail e eu respondo com os próximos passos.</p></details>
<details><summary>Quanto tempo leva um projeto?</summary><p>Depende do escopo. Combinamos o prazo antes de começar.</p></details>
<details><summary>Como fica o valor?</summary><p>Depois de entender sua necessidade eu envio uma proposta com o que será entregue e o investimento.</p></details>
</div></section>
{cta()}
'''

projetos=f'''
<section class="page-head"><div class="wrap narrow"><p class="eyebrow">Projetos</p><h1>O que eu construo além dos posts</h1>
<p class="lead">Ferramentas próprias criadas para resolver problemas reais de marketing e comunicação.</p></div></section>
<section class="sec"><div class="wrap">
<article class="proj"><div><span class="tag">Agência · No ar</span><h2>BRDG Creative</h2>
<p>Minha agência de social media, sites e design. O site tem painel próprio para editar páginas, blog e portfólio, cria páginas de links para clientes com QR code e relatório de acessos, e funciona em português e inglês para atender clientes no Brasil e na Inglaterra.</p>
<a class="btn btn-out" href="https://brdgcreative.com" rel="noopener">Visitar brdgcreative.com</a></div></article>
<article class="proj"><div><span class="tag">Sinalização digital · Em testes</span><h2>TelaFlow</h2>
<p>Sistema para publicar vídeos e imagens em TVs de lojas, clínicas e restaurantes. O cliente organiza playlists e campanhas pelo painel, e as telas atualizam sozinhas. Tem aplicativo para Android TV e player que roda no navegador.</p></div></article>
<article class="proj"><div><span class="tag">Design · Uso interno</span><h2>Estúdio</h2>
<p>Editor de design que roda no navegador, para criar posts, banners e peças rápidas sem depender de programas pesados. Feito sob medida para o meu fluxo de trabalho.</p></div></article>
</div></section>
{cta("Precisa de algo parecido?","Posso adaptar esse tipo de solução para o seu negócio.")}
'''

contato=f'''
<section class="page-head"><div class="wrap narrow"><p class="eyebrow">Contato</p><h1>Vamos conversar?</h1>
<p class="lead">Me conte sobre o seu projeto. Respondo pelo mesmo canal que você escolher.</p></div></section>
<section class="sec"><div class="wrap narrow">
<ul class="contact">
<li><b>WhatsApp</b><span>O jeito mais rápido de falar comigo.</span><a class="btn" href="{WA}">Chamar no WhatsApp</a></li>
<li><b>E-mail</b><span>{MAIL}</span><a class="btn btn-out" href="mailto:{MAIL}">Enviar e-mail</a></li>
<li><b>Instagram</b><span>@eu.sou.maikel</span><a class="btn btn-out" href="{IG}" rel="noopener">Abrir Instagram</a></li>
</ul>
<p class="note">Dica: conte quem é a marca, o que você quer alcançar e para quando precisa. Isso acelera a proposta.</p>
</div></section>
'''

P=[("index.html","Maikel Robert — Marketing, social media e design","Social media, identidade visual e conteúdo para marcas que querem ser lembradas. Publicitário e designer.",home,"/"),
("sobre.html","Sobre — Maikel Robert","Publicitário e designer. Conheça a história e o jeito de trabalhar de Maikel Robert.",sobre,"/sobre"),
("servicos.html","Serviços — Maikel Robert","Social media, identidade visual, design gráfico, estratégia, sites e sinalização digital.",servicos,"/servicos"),
("projetos.html","Projetos — Maikel Robert","BRDG Creative, TelaFlow e Estúdio: ferramentas criadas para marketing e comunicação.",projetos,"/projetos"),
("contato.html","Contato — Maikel Robert","Fale com Maikel Robert pelo WhatsApp, e-mail ou Instagram.",contato,"/contato")]
for f,t,d,b,a in P:
    open(f,"w",encoding="utf-8").write(page(f,t,d,b,a))
urls="".join(f"<url><loc>{SITE}{a if a!='/' else '/'}</loc></url>" for *_,a in P)
open("sitemap.xml","w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
print("ok",len(P),"páginas")
