import json, html, os, datetime
# ===== DADOS PARA TROCAR ANTES DE PUBLICAR =====
DOM="https://www.usecharmy.com"   # domínio real, com https://www.
WA="5511994628194"                # WhatsApp comercial (55 + DDD + número)
GSC=""                            # código do Google Search Console (meta tag), se usar esse método
# ===============================================
WA_LINK=f"https://wa.me/{WA}?text=Ol%C3%A1!%20Quero%20um%20or%C3%A7amento%20da%20Charmy"
IG="https://www.instagram.com/charmy.br/"
NAME="Charmy - Charm Bar e Experiências"   # igual ao nome do Perfil da Empresa no Google
OUT=os.path.dirname(os.path.abspath(__file__))
def w(name,text):
    # sempre UTF-8: sem isso o Windows grava em cp1252 e quebra acentos e o "✦"
    with open(os.path.join(OUT,name),'w',encoding='utf-8',newline='\n') as f: f.write(text)

pages=[
 dict(slug="charm-bar-eventos-corporativos",nav="Eventos corporativos",
  title="Charm Bar para Eventos Corporativos em São Paulo | Charmy",
  desc="Charm Bar para eventos corporativos em São Paulo: oficina de chaveiros e acessórios personalizados com a sua marca. Materiais e facilitação inclusos.",
  h1="Charm Bar para eventos corporativos em São Paulo",
  lead="Uma estação onde cada convidado monta o próprio chaveiro ou acessório, com pingentes escolhidos e o pin da sua marca. Vira brinde, vira conteúdo e vira lembrança.",
  img="estacao-pedrarias", price="a partir de R$ 75 por pessoa",
  bullets=["Pingentes temáticos alinhados à campanha","Pin personalizado com o nome da marca","Estação montada, facilitação e desmontagem","Atendemos SP, Grande SP e outras cidades"],
  sections=[("Para quais eventos funciona","Confraternizações de fim de ano, lançamentos de produto, convenções, eventos para influenciadoras, ações de endomarketing e treinamentos. A Charm Bar se adapta ao tema e às cores da marca."),
            ("Por que marcas escolhem a Charm Bar","É uma experiência que as pessoas vivem e postam. Em vez de um brinde genérico, cada convidado leva uma peça que ele mesmo criou, com a identidade da marca.")],
  faq=[("Quantas pessoas a Charm Bar atende?","Montamos estações para grupos de 10 a mais de 200 participantes, com a equipe dimensionada para o tamanho do evento."),
       ("Vocês atendem fora de São Paulo?","Sim. Para eventos fora de São Paulo, o deslocamento da equipe é cobrado à parte, como reembolso."),
       ("Dá para personalizar com a marca?","Sim. Criamos pins personalizados com o nome ou logo da marca e escolhemos pingentes no tema da campanha.")]),
 dict(slug="keychain-bar-chaveiro-personalizado",nav="Keychain Bar",
  title="Keychain Bar: Oficina de Chaveiro Personalizado em SP | Charmy",
  desc="Keychain Bar da Charmy: oficina de chaveiros personalizados para eventos, ativações e festas em São Paulo. Cada participante monta e leva o seu.",
  h1="Keychain Bar: oficina de chaveiro personalizado",
  lead="Mosquetões, correntes, letras, pingentes e miçangas para cada participante montar um chaveiro com a cara dele. Ideal para eventos, lojas e festas.",
  img="chaveiros-personalizados", price="a partir de R$ 60 por pessoa",
  bullets=["Mosquetões, argolas e correntes","Letras e pingentes temáticos","Opção com porta-polaroide","Facilitadora orientando cada participante"],
  sections=[("Como funciona","A Charmy monta a estação, apresenta os materiais e orienta cada participante a escolher as peças e montar o chaveiro, que fica pronto na hora."),
            ("Temas","Natal, verão e praia, romântico, cores da marca ou do aniversariante. A curadoria das peças é feita para cada evento.")],
  faq=[("Quanto tempo leva para montar um chaveiro?","Em média 15 a 25 minutos por pessoa, com apoio da facilitadora."),
       ("Precisa de experiência?","Não. Qualquer pessoa consegue montar, a facilitadora acompanha do início ao fim.")]),
 dict(slug="bedazzling",nav="Bedazzling",
  title="Oficina de Bedazzling em São Paulo: Pedrarias e Strass | Charmy",
  desc="Oficina de bedazzling em São Paulo: personalize produtos, frascos e acessórios com strass, pérolas e pedrarias. Para eventos, marcas e grupos.",
  h1="Oficina de bedazzling em São Paulo",
  lead="Strass, pérolas e pedrarias para transformar produtos do dia a dia em peças únicas. Perfeito para marcas de beleza e ativações em loja.",
  img="produtos-bedazzling", price="a partir de R$ 60 por pessoa",
  bullets=["Strass, pérolas e pedras em vários formatos","Pinças, colas e ferramentas de aplicação","Curadoria de cores para cada evento","Produtos da marca personalizados na hora"],
  sections=[("O que dá para personalizar","Frascos de perfume e body splash, embalagens de maquiagem, cases de celular, garrafas e acessórios."),
            ("Para marcas de beleza","O bedazzling transforma o produto da marca no centro da experiência. A cliente personaliza e leva para casa um item exclusivo.")],
  faq=[("Os produtos são fornecidos pela Charmy?","Normalmente os produtos a personalizar são da marca ou do cliente. A Charmy leva todos os materiais de aplicação.")]),
 dict(slug="festa-aniversario-oficina-de-acessorios",nav="Aniversários",
  title="Oficina de Acessórios para Festa de Aniversário em SP | Charmy",
  desc="Festa de aniversário diferente em São Paulo: oficina de chaveiros, pulseiras e colares para os convidados criarem e levarem para casa.",
  h1="Oficina de acessórios para festa de aniversário",
  lead="Uma atividade que diverte e ainda vira lembrancinha: cada convidado cria um chaveiro, pulseira ou colar durante a festa.",
  img="colar-personalizado", price="chaveiros a partir de R$ 60 · pulseiras e colares R$ 120 por pessoa",
  bullets=["Festas de 15 anos, aniversários e chás","Chaveiros, pulseiras e colares","Materiais e facilitação inclusos","Atendemos em casa, salão ou espaço de festa"],
  sections=[("Uma festa que vira lembrança","Em vez de lembrancinha comprada, os convidados levam uma peça que eles mesmos fizeram."),
            ("Como reservar","Envie a data, o local e o número de convidados pelo WhatsApp. A data fica reservada após o pagamento de 50% do valor.")],
  faq=[("A partir de quantos convidados?","Atendemos a partir de 10 participantes."),("Quanto tempo dura?","O padrão é de 2 a 4 horas, conforme o número de convidados.")]),
 dict(slug="ativacao-de-marca-em-loja",nav="Ativação em loja",
  title="Ativação de Marca em Loja e Shopping | Charm Bar Charmy",
  desc="Ativação de marca em loja e shopping com Charm Bar: na compra de produtos, o cliente personaliza um charm ou acessório. Mais fluxo e conteúdo para a marca.",
  h1="Ativação de marca em loja e shopping",
  lead="Uma Charm Bar no balcão da loja: na compra de produtos da marca, a cliente ganha e personaliza um charm na hora. Gera fluxo, venda e conteúdo.",
  img="oficina-em-grupo", price="a partir de R$ 75 por pessoa",
  bullets=["Mecânica de compra com brinde personalizado","Funciona em balcão ou camarim cedido pela loja","Ações de 1 ou vários dias","Charm, chaveiro ou bedazzling no produto"],
  sections=[("Como a ação funciona","A loja define a mecânica (ex.: compre 2, ganhe o charm). A Charmy leva os materiais e uma facilitadora orienta cada cliente a montar a peça."),
            ("Resultados para a marca","Mais tempo da cliente na loja, incentivo à compra e conteúdo espontâneo nas redes.")],
  faq=[("A loja precisa de estrutura?","Só de um balcão ou espaço pequeno. A Charmy leva todos os materiais."),("Vocês fazem ações em outras cidades?","Sim, com deslocamento cobrado como reembolso.")]),
]

CSS=""":root{--bg:#FDF5F1;--ink:#4A3A4A;--plum:#76596F;--gold:#B8994F;--muted:#7D6E78;--line:#EADCDC;--pink:#F6E4EA}
@font-face{font-family:Lato;font-weight:400;font-display:swap;src:url(fonts/lato-latin-400-normal.woff2)}
@font-face{font-family:Lato;font-weight:700;font-display:swap;src:url(fonts/lato-latin-700-normal.woff2)}
@font-face{font-family:Lato;font-weight:900;font-display:swap;src:url(fonts/lato-latin-900-normal.woff2)}
*{box-sizing:border-box;margin:0;padding:0}body{font-family:Lato,system-ui,sans-serif;background:var(--bg);color:var(--ink);line-height:1.6}
a{color:var(--plum)}img{max-width:100%;display:block}
.wrap{max-width:1080px;margin:0 auto;padding:0 20px}
header{position:sticky;top:0;background:rgba(253,245,241,.95);backdrop-filter:blur(6px);border-bottom:1px solid var(--line);z-index:5}
.nav{display:flex;align-items:center;justify-content:space-between;height:68px;gap:16px}
.nav img{height:52px;width:auto}.nav ul{display:flex;gap:18px;list-style:none;font-size:14px}.nav ul a{text-decoration:none;color:var(--ink)}
.btn{display:inline-block;background:var(--plum);color:#fff!important;text-decoration:none;padding:12px 22px;border-radius:999px;font-weight:700}
.btn.ghost{background:transparent;color:var(--plum)!important;border:1.5px solid var(--plum)}
.kicker{font-size:12px;font-weight:700;letter-spacing:3px;text-transform:uppercase;color:var(--gold)}
.hero{display:grid;grid-template-columns:1.1fr 1fr;gap:40px;align-items:center;padding-top:56px;padding-bottom:56px}
h1{font-size:clamp(32px,5vw,52px);line-height:1.08;font-weight:900;letter-spacing:-1px;margin:10px 0 16px}
h1 .sub{display:block;font-size:.5em;font-weight:700;color:var(--plum);letter-spacing:0;line-height:1.25;margin-top:12px}
.intro{max-width:760px}.intro p{margin-bottom:12px;font-size:17px}
h2{font-size:28px;font-weight:900;margin-bottom:12px}h3{font-size:19px;margin-bottom:6px}
.lead{font-size:18px;color:var(--muted);margin-bottom:24px}
.hero img{border-radius:20px;aspect-ratio:4/5;object-fit:cover;width:100%}
.price{display:inline-block;background:#fff;border:1px solid var(--line);border-radius:999px;padding:6px 14px;font-weight:700;color:var(--plum);margin-bottom:20px}
section{padding:48px 0}.alt{background:#fff;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:18px}
.card{background:#fff;border:1px solid var(--line);border-radius:16px;overflow:hidden;text-decoration:none;color:var(--ink);display:block}
.card img{aspect-ratio:4/3;object-fit:cover;width:100%}.card div{padding:16px}.card p{color:var(--muted);font-size:15px}
ul.check{list-style:none;display:grid;gap:10px}ul.check li{padding-left:26px;position:relative}
ul.check li:before{content:"✦";position:absolute;left:0;color:var(--gold)}
.steps{counter-reset:s;display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:18px}
.steps div{background:var(--pink);border-radius:16px;padding:20px}.steps div:before{counter-increment:s;content:counter(s);display:inline-flex;width:30px;height:30px;border-radius:50%;border:1.5px solid var(--gold);align-items:center;justify-content:center;font-weight:700;background:#fff;margin-bottom:8px}
details{background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px 18px;margin-bottom:10px}summary{font-weight:700;cursor:pointer}details p{margin-top:8px;color:var(--muted)}
.cta{background:var(--plum);color:#fff;border-radius:24px;padding:40px;text-align:center}.cta h2{color:#fff}.cta p{opacity:.9;margin-bottom:20px}.cta .btn{background:#fff;color:var(--plum)!important}
footer{padding:32px 0;font-size:14px;color:var(--muted);border-top:1px solid var(--line)}footer .wrap{display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px}
.wa{position:fixed;right:18px;bottom:18px;background:#25D366;color:#fff;border-radius:999px;padding:12px 18px;font-weight:700;text-decoration:none;box-shadow:0 6px 20px rgba(0,0,0,.18);z-index:9}
@media(max-width:820px){.hero{grid-template-columns:1fr;padding-top:28px;padding-bottom:28px}.hero img{aspect-ratio:4/3}
.nav{flex-wrap:wrap;height:auto;padding-top:8px;padding-bottom:6px;row-gap:4px}.nav img{height:44px}
.nav ul{order:3;width:100%;overflow-x:auto;white-space:nowrap;gap:16px;padding-bottom:4px;scrollbar-width:none}.nav ul::-webkit-scrollbar{display:none}}"""

def schema_org():
    return {"@context":"https://schema.org","@type":"LocalBusiness","name":NAME,"alternateName":"Charmy","description":"Charm Bar, Keychain Bar e oficinas de bedazzling para eventos corporativos, ativações de marca e festas.",
      "url":DOM,"image":f"{DOM}/img/estacao-pedrarias.webp","logo":f"{DOM}/img/logo.png","telephone":"+"+WA,
      "areaServed":["São Paulo","Grande São Paulo","Campinas"],"address":{"@type":"PostalAddress","addressLocality":"São Paulo","addressRegion":"SP","addressCountry":"BR"},
      "sameAs":[IG],"priceRange":"R$ 60 - R$ 120 por pessoa"}

def head(title,desc,path,extra="",img="estacao-pedrarias",robots=""):
    url=f"{DOM}/{path}"
    gsc=f'<meta name="google-site-verification" content="{html.escape(GSC)}">' if GSC else ""
    rob=f'<meta name="robots" content="{robots}">' if robots else ""
    return f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{url}">{gsc}{rob}
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{DOM}/img/{img}.webp"><meta property="og:locale" content="pt_BR">
<link rel="icon" href="img/logo.png"><link rel="stylesheet" href="style.css">
<script type="application/ld+json">{json.dumps(schema_org(),ensure_ascii=False)}</script>{extra}</head><body>"""

def nav():
    items="".join(f'<li><a href="{p["slug"]}.html">{p["nav"]}</a></li>' for p in pages)
    return f'<header><div class="wrap nav"><a href="index.html"><img src="img/logo.png" alt="Charmy" width="52" height="52"></a><ul>{items}</ul><a class="btn" href="{WA_LINK}">Orçamento</a></div></header><main>'
def foot():
    links=" · ".join(f'<a href="{p["slug"]}.html">{p["nav"]}</a>' for p in pages)
    return f'''</main><footer><div class="wrap"><span>© 2026 {NAME} · São Paulo/SP</span><span>{links} · <a href="{IG}">@charmy.br</a></span></div></footer>
<a class="wa" href="{WA_LINK}" aria-label="Falar no WhatsApp">WhatsApp</a></body></html>'''
def cta():
    return f'<section><div class="wrap"><div class="cta"><h2>Vamos montar a sua Charm Bar?</h2><p>Envie a data, o local e o número de participantes. Respondemos com o orçamento.</p><a class="btn" href="{WA_LINK}">Pedir orçamento no WhatsApp</a></div></div></section>'
STEPS='<div class="steps"><div><h3>Boas-vindas</h3>Apresentamos os materiais e o tema.</div><div><h3>Escolha</h3>Cada participante escolhe peças e combinações.</div><div><h3>Montagem guiada</h3>A facilitadora acompanha cada pessoa.</div><div><h3>Leva para casa</h3>A peça fica pronta na hora.</div></div>'

for p in pages:
    faq_ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in p["faq"]]}
    bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Início","item":DOM+"/"},{"@type":"ListItem","position":2,"name":p["nav"],"item":f'{DOM}/{p["slug"]}.html'}]}
    extra=f'<script type="application/ld+json">{json.dumps(faq_ld,ensure_ascii=False)}</script><script type="application/ld+json">{json.dumps(bc,ensure_ascii=False)}</script>'
    secs="".join(f'<div><h3>{t}</h3><p>{c}</p></div>' for t,c in p["sections"])
    faq="".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in p["faq"])
    others="".join(f'<a class="card" href="{o["slug"]}.html"><img src="img/{o["img"]}.webp" alt="{o["h1"]}" loading="lazy"><div><h3>{o["nav"]}</h3></div></a>' for o in pages if o is not p)
    body=f'''{nav()}<div class="wrap hero"><div><p class="kicker">Charmy · São Paulo</p><h1>{p["h1"]}</h1><p class="lead">{p["lead"]}</p><span class="price">{p["price"]}</span><br><a class="btn" href="{WA_LINK}">Pedir orçamento</a></div>
<img src="img/{p["img"]}.webp" alt="{p["h1"]} – Charmy" width="700" height="875"></div>
<section class="alt"><div class="wrap"><h2>O que está incluso</h2><ul class="check">{"".join(f"<li>{b}</li>" for b in p["bullets"])}</ul></div></section>
<section><div class="wrap"><div class="grid">{secs}</div></div></section>
<section class="alt"><div class="wrap"><h2>Como funciona</h2>{STEPS}</div></section>
<section><div class="wrap"><h2>Perguntas frequentes</h2>{faq}</div></section>{cta()}
<section class="alt"><div class="wrap"><h2>Outras experiências</h2><div class="grid">{others}</div></div></section>{foot()}'''
    w(f'{p["slug"]}.html',head(p["title"],p["desc"],f'{p["slug"]}.html',extra,p["img"])+body)

cards="".join(f'<a class="card" href="{p["slug"]}.html"><img src="img/{p["img"]}.webp" alt="{p["h1"]}" loading="lazy"><div><h3>{p["nav"]}</h3><p>{p["price"]}</p></div></a>' for p in pages)
home_faq=[("O que é uma Charm Bar?","É uma estação de personalização onde cada participante monta o próprio chaveiro, charm ou acessório, com materiais e facilitação da Charmy."),
          ("Onde a Charmy atende?","Em São Paulo e Grande São Paulo. Também vamos a Campinas e outras cidades, com o deslocamento cobrado à parte."),
          ("Como funciona o pagamento?","50% na aprovação, para reservar a data, e 50% no dia do evento.")]
faq_ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in home_faq]}
home=head("Charm Bar em São Paulo para Eventos e Festas | Charmy","Charm Bar em São Paulo: experiências de personalização com chaveiros, charms, pulseiras e bedazzling para eventos corporativos, ativações de marca e festas.","",f'<script type="application/ld+json">{json.dumps(faq_ld,ensure_ascii=False)}</script>',"oficina-em-grupo")+f'''{nav()}
<div class="wrap hero"><div><p class="kicker">Charm Bar · DIY · Personalização</p><h1>Charm Bar em São Paulo<span class="sub">Experiências que as pessoas criam, levam e postam</span></h1>
<p class="lead">A Charmy leva Charm Bar, Keychain Bar e oficinas de bedazzling para eventos corporativos, ativações de marca e festas em São Paulo.</p>
<a class="btn" href="{WA_LINK}">Pedir orçamento</a> <a class="btn ghost" href="#experiencias">Ver experiências</a></div>
<img src="img/oficina-em-grupo.webp" alt="Charm Bar da Charmy em São Paulo: convidados montando chaveiros e acessórios" width="700" height="875"></div>
<section><div class="wrap intro"><h2>Charm Bar para eventos, marcas e festas</h2><p>A Charm Bar é uma estação de personalização: os convidados escolhem pingentes, letras, correntes e pedrarias e montam o próprio chaveiro, charm, pulseira ou colar, com a orientação de uma facilitadora da Charmy. Cada pessoa sai do evento com uma peça única, feita por ela.</p><p>Levamos a experiência completa para eventos corporativos, ativações de marca em lojas e shoppings, confraternizações, lançamentos e festas de aniversário em São Paulo e na Grande São Paulo, além de Campinas e outras cidades. Materiais, montagem da estação, facilitação e desmontagem estão inclusos.</p></div></section>
<section class="alt" id="experiencias"><div class="wrap"><p class="kicker">Experiências</p><h2>Escolha o formato</h2><div class="grid">{cards}</div></div></section>
<section><div class="wrap"><p class="kicker">Como funciona</p><h2>Do orçamento à peça pronta</h2>{STEPS}</div></section>
<section class="alt"><div class="wrap"><h2>Por que a Charmy</h2><ul class="check"><li>Materiais, montagem, facilitação e desmontagem inclusos</li><li>Curadoria de peças no tema e nas cores de cada evento</li><li>Pin personalizado com a marca em eventos corporativos</li><li>Experiência que gera conteúdo espontâneo nas redes</li></ul></div></section>
<section><div class="wrap"><h2>Perguntas frequentes</h2>{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in home_faq)}</div></section>{cta()}{foot()}'''
w('index.html',home)
w('404.html',head("Página não encontrada | Charmy","Esta página não existe. Veja as experiências da Charmy.","404.html",robots="noindex")+f'''{nav()}<div class="wrap" style="padding:72px 20px;text-align:center"><h1>Página não encontrada</h1><p class="lead">O endereço pode ter mudado.</p><a class="btn" href="index.html">Ir para o início</a></div>{foot()}''')
w('style.css',CSS)
w('robots.txt',f"User-agent: *\nAllow: /\nSitemap: {DOM}/sitemap.xml\n")
w('.nojekyll',"")
w('CNAME',DOM.split('://',1)[1]+"\n")   # domínio próprio no GitHub Pages
hoje=datetime.date.today().isoformat()
urls=[DOM+"/"]+[f'{DOM}/{p["slug"]}.html' for p in pages]
w('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"  <url><loc>{u}</loc><lastmod>{hoje}</lastmod></url>\n" for u in urls)+'</urlset>\n')
print("ok")
