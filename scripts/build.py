"""Genera el sitio estático de EnQentra a partir de data/salones.json.
Uso: python3 scripts/build.py   (escribe en public/)"""
import json, html, pathlib, urllib.parse

RAIZ = pathlib.Path(__file__).resolve().parent.parent
PUB = RAIZ / "public"
SALONES = json.loads((RAIZ / "data" / "salones.json").read_text(encoding="utf-8"))
DOMINIO = "https://enqentramx.com"
CIUDAD = "Oaxaca"
e = html.escape

HEAD = """<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titulo}</title><meta name="description" content="{desc}"><link rel="canonical" href="{url}">
<meta property="og:title" content="{titulo}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta name="theme-color" content="#120B24">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><circle cx='50' cy='50' r='50' fill='%23FF2E7E'/><text x='50' y='70' text-anchor='middle' font-size='62' font-weight='800' fill='white' font-family='sans-serif'>Q</text></svg>">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,800&family=DM+Sans:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css"></head>"""

NAV = """<header class="nav"><div class="wrap"><a href="/" class="logo">en<span class="q">Q</span>entra<small>OAXACA</small></a>
<nav><a href="/#salones">Salones</a><a href="/#como">Cómo funciona</a><a href="/#duenos" class="cta">¿Tienes un salón?</a></nav></div></header>"""

FOOT = """<footer><div class="wrap"><a href="/" class="logo">en<span class="q">Q</span>entra</a>
<span>Salones, jardines y quintas para tu evento en Oaxaca · © 2026 EnQentra</span></div></footer>
<script src="/assets/app.js"></script></body></html>"""

EVENTOS = [("Todos", "✨"), ("Bodas", "💍"), ("XV años", "👑"), ("Infantiles", "🎈"), ("Bautizos", "🕊️"),
           ("Cumpleaños", "🎂"), ("Graduaciones", "🎓"), ("Empresariales", "💼")]

def home():
    zonas = len({s["zona"] for s in SALONES})
    chips = "".join(f'<button class="chip{" on" if n=="Todos" else ""}" data-ev="{n}"><i>{ic}</i>{n}</button>' for n, ic in EVENTOS)
    datos = json.dumps([{k: s[k] for k in ("slug", "nombre", "tipo", "zona", "eventos")} for s in SALONES], ensure_ascii=False)
    cuerpo = f"""<body data-pagina="home">{NAV}
<section class="hero"><div class="picado"></div>
<span class="burbuja" style="width:180px;height:180px;right:8%;top:30%;background:radial-gradient(circle at 30% 30%,#FFB21A,#FF2E7E)"></span>
<span class="burbuja" style="width:90px;height:90px;right:24%;bottom:14%;background:radial-gradient(circle at 30% 30%,#14C4A2,#2F6BFF);animation-delay:-3s"></span>
<div class="wrap" style="position:relative;z-index:2">
<h1>El lugar para tu <span class="gira"><span>boda</span></span> en Oaxaca.</h1>
<p class="lead">Salones, jardines y quintas en un solo lugar. Elige la fecha, compara y pregunta directo al salón por WhatsApp. Sin intermediarios.</p>
<form class="buscador" onsubmit="return false"><input id="q" placeholder="Busca salón o zona: Xoxo, Centro…" autocomplete="off"><button id="buscar">Buscar</button></form>
<div class="stats"><div><b>{len(SALONES)}</b><span>lugares para eventos</span></div><div><b>{zonas}</b><span>zonas de Oaxaca</span></div><div><b>0%</b><span>comisión por reservar</span></div></div>
</div></section>

<section class="directorio" id="salones"><div class="wrap">
<h2 class="titulo">¿Qué vas a celebrar?</h2><p class="sub">Filtra por tipo de evento y zona. Guarda tus favoritos con ♥ para comparar.</p>
<div class="filtros">{chips}</div>
<div class="barra"><span class="conteo" id="conteo"></span><select id="zona" aria-label="Zona"><option>Todas</option></select></div>
<div class="grid" id="grid"></div></div></section>

<section class="como" id="como"><div class="wrap">
<h2 class="titulo">Tu evento, en 3 pasos.</h2>
<div class="pasos">
<div class="paso"><div class="n" style="background:var(--rosa)">1</div><h4>Explora</h4><p>Filtra por tipo de evento y zona. Guarda en tu lista los que te gusten.</p></div>
<div class="paso"><div class="n" style="background:var(--morado)">2</div><h4>Elige tu fecha</h4><p>En cada salón marca el día en el calendario, tu tipo de evento y cuántos invitados esperas.</p></div>
<div class="paso"><div class="n" style="background:var(--jade)">3</div><h4>Pregunta directo</h4><p>Te abrimos WhatsApp con el mensaje listo para el salón. Ellos te responden con precios y paquetes.</p></div>
</div></div></section>

<section class="duenos" id="duenos"><div class="wrap grid2">
<div><h2 class="titulo">¿Tienes un salón?<br>Que te <span style="color:var(--cempa)">enQentren</span>.</h2>
<ul><li>Tu propia página con fotos, ubicación en mapa y reseñas de Google.</li>
<li>Calendario de fechas ocupadas: deja de contestar "¿tienen el 14?" mil veces.</li>
<li>Panel para actualizar fotos, paquetes y fechas tú mismo.</li>
<li>Los clientes te llegan directo a tu WhatsApp. Cero comisiones.</li></ul></div>
<div class="precio"><span class="tag">PARA SALONES</span>
<div class="monto" style="font-size:clamp(2.4rem,4.5vw,3.4rem)">Activa tu perfil</div><p>Sube tus fotos, paquetes y fechas ocupadas, y recibe clientes directo en tu WhatsApp.</p>
<a class="btn blanco" data-ventas target="_blank" rel="noopener">Quiero más información →</a></div>
</div></section>
<button class="milista" aria-label="Mi lista"><span>Mi lista</span><b>0</b></button>
<script>window.SALONES={datos};</script>
{FOOT}"""
    titulo = "EnQentra · Salones de eventos en Oaxaca: bodas, XV años, infantiles"
    desc = "Encuentra salones, jardines y quintas para tu evento en Oaxaca. Elige fecha y pregunta directo por WhatsApp."
    return HEAD.format(titulo=e(titulo), desc=e(desc), url=DOMINIO + "/") + cuerpo

def perfil(s):
    tel_wa = "".join(c for c in s["tel"] if c.isdigit())
    mapa = f'https://maps.google.com/maps?q={s["lat"]},{s["lng"]}&z=16&output=embed'
    resenas = "https://www.google.com/maps/search/?" + urllib.parse.urlencode({"api": 1, "query": s["nombre"], "query_place_id": s["pid"]})
    como_llegar = "https://www.google.com/maps/dir/?" + urllib.parse.urlencode({"api": 1, "destination": f'{s["lat"]},{s["lng"]}', "destination_place_id": s["pid"]})
    evs = ", ".join(s["eventos"][:-1]) + " y " + s["eventos"][-1] if len(s["eventos"]) > 1 else s["eventos"][0]
    tipos = "".join(f"<option>{t}</option>" for t in ["Boda", "XV años", "Fiesta infantil", "Bautizo", "Cumpleaños", "Graduación", "Evento empresarial", "Otro evento"])
    otros = [o for o in SALONES if o["slug"] != s["slug"] and (o["zona"] == s["zona"] or o["tipo"] == s["tipo"])][:3]
    if len(otros) < 3:
        otros += [o for o in SALONES if o["slug"] != s["slug"] and o not in otros][: 3 - len(otros)]
    tarjetas = "".join(f'''<a class="card" href="/{o["slug"]}/"><div class="portada portada-mini" data-seed="{o["slug"]}" data-nombre="{e(o["nombre"])}"></div>
<div class="info"><h3>{e(o["nombre"])}</h3><div class="zona">📍 {e(o["zona"])}</div></div></a>''' for o in otros)
    ld = {"@context": "https://schema.org", "@type": "EventVenue", "name": s["nombre"], "telephone": s["tel"],
          "address": {"@type": "PostalAddress", "streetAddress": s["direccion"], "addressRegion": "Oaxaca", "addressCountry": "MX"},
          "geo": {"@type": "GeoCoordinates", "latitude": s["lat"], "longitude": s["lng"]}, "url": f'{DOMINIO}/{s["slug"]}/'}
    cuerpo = f"""<body data-pagina="perfil">{NAV}
<section class="p-hero"><div class="fondo"></div><div class="wrap">
<div class="migas"><a href="/">Inicio</a> / <a href="/#salones">Salones en Oaxaca</a> / {e(s["zona"])}</div>
<h1>{e(s["nombre"])}</h1>
<div class="p-meta"><span>{e(s["tipo"])}</span><span>📍 {e(s["zona"])}</span>{"".join(f"<span>{e(x)}</span>" for x in s["eventos"])}<span class="sinver">Perfil sin verificar</span></div>
</div></section>

<div class="wrap p-cuerpo"><div>
<div class="bloque"><h2>Sobre el lugar</h2>
<p>{e(s["nombre"])} es un {e(s["tipo"].lower())} en {e(s["zona"])}, Oaxaca, para {e(evs.lower().replace("xv años","XV años"))}. Elige tu fecha en el calendario y pregunta directo al lugar por WhatsApp por precios, paquetes y capacidad.</p></div>

<div class="bloque"><h2>Fotos</h2>
<div class="galeria"><div><span>Las fotos de este lugar<br>llegan cuando el salón active su perfil</span></div><div></div><div></div><div></div><div></div></div></div>

<div class="bloque"><h2>Ubicación</h2>
<div class="mapa"><iframe src="{e(mapa)}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" title="Mapa de {e(s["nombre"])}"></iframe></div>
<div class="dir"><span>{e(s["direccion"])}</span><a class="btn borde" href="{e(como_llegar)}" target="_blank" rel="noopener">Cómo llegar →</a></div></div>

<div class="bloque resenas"><div class="g"><div class="logoG">G</div><div><h2 style="margin:0">Reseñas</h2><p>Lee lo que dicen quienes ya celebraron aquí.</p></div></div>
<a class="btn borde" href="{e(resenas)}" target="_blank" rel="noopener">Ver reseñas en Google →</a></div>

<div class="dueno-banner"><div><h3>¿Este es tu salón?</h3><p>Sube tus fotos, paquetes y fechas ocupadas, y recibe clientes directo en tu WhatsApp.</p></div>
<a class="btn rosa" data-ventas target="_blank" rel="noopener">Activar perfil →</a></div>
</div>

<aside class="reserva"><div class="top"><h3>¿Está libre tu fecha?</h3><p>Elige el día y pregunta directo al salón.</p></div>
<div class="cuerpo">
<div class="cal-head"><button id="prev" type="button" aria-label="Mes anterior">‹</button><b id="mes"></b><button id="next" type="button" aria-label="Mes siguiente">›</button></div>
<div class="cal" id="cal"></div>
<div class="campo"><label for="tipo">Tipo de evento</label><select id="tipo">{tipos}</select></div>
<div class="campo"><label for="inv">Invitados (aprox.)</label><input id="inv" type="number" min="10" step="10" placeholder="Ej. 150"></div>
<a class="btn verde" id="pedir" target="_blank" rel="noopener"><span>Preguntar disponibilidad</span></a>
<a class="tel" href="tel:+{tel_wa}">o llama al {e(s["tel"])}</a>
<button class="btn borde fav-perfil" type="button" style="width:100%;margin-top:12px"></button>
<p class="nota">EnQentra no cobra comisión. Tu mensaje llega directo al salón.</p>
</div></aside></div>

<section class="parecidos"><div class="wrap"><h2 class="titulo" style="font-size:2rem;margin-bottom:22px">También te pueden gustar</h2><div class="grid">{tarjetas}</div></div></section>
<script>window.SALON={json.dumps({k: s[k] for k in ("slug", "nombre", "tel")}, ensure_ascii=False)};</script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
{FOOT}"""
    titulo = f'{s["nombre"]} · {s["tipo"]} en {s["zona"]}, Oaxaca | EnQentra'
    desc = f'{s["nombre"]}: {s["tipo"].lower()} en {s["zona"]}, Oaxaca, para {evs.lower().replace("xv años","XV años")}. Revisa ubicación y pregunta por tu fecha.'
    return HEAD.format(titulo=e(titulo), desc=e(desc), url=f'{DOMINIO}/{s["slug"]}/') + cuerpo

def main():
    (PUB / "index.html").write_text(home(), encoding="utf-8")
    for s in SALONES:
        d = PUB / s["slug"]; d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(perfil(s), encoding="utf-8")
    urls = [DOMINIO + "/"] + [f'{DOMINIO}/{s["slug"]}/' for s in SALONES]
    (PUB / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{u}</loc></url>" for u in urls) + "</urlset>", encoding="utf-8")
    (PUB / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMINIO}/sitemap.xml\n", encoding="utf-8")
    print(f"OK: {len(SALONES)} perfiles + home")

if __name__ == "__main__":
    main()
