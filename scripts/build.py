"""Genera el sitio estático de EnQentra a partir de data/salones.json (+ data/demo.json).
Uso: python3 scripts/build.py   (escribe en public/)"""
import json, html, pathlib, urllib.parse

RAIZ = pathlib.Path(__file__).resolve().parent.parent
PUB = RAIZ / "public"
SALONES = json.loads((RAIZ / "data" / "salones.json").read_text(encoding="utf-8"))
SERVICIOS = json.loads((RAIZ / "data" / "servicios.json").read_text(encoding="utf-8"))
SERV_F = [v for v in SERVICIOS if v.get("fotos")]  # con fotos: los que se muestran en tarjetas
CATS = [("chispa","DJ y audio"),("corazon","Decoración"),("todos","Mobiliario y carpas"),("cumpleanos","Banquetes y snacks"),("camara","Foto y video"),("infantiles","Inflables y show"),("estrella","Pasteles y postres"),("bodas","Flores y arreglos"),("xv","Novias y belleza")]
DEMO = json.loads((RAIZ / "data" / "demo.json").read_text(encoding="utf-8"))
DOMINIO = "https://enqentramx.com"
WA_VENTAS = "529511836468"  # mismo WhatsApp que LicLink
import hashlib
VER = hashlib.md5((RAIZ / "data" / "salones.json").read_bytes()).hexdigest()[:8]
e = html.escape
MARCA = (RAIZ / "public" / "assets" / "marca.svg").read_text(encoding="utf-8").strip()

# ---------- íconos (línea 24px) ----------
ICONOS = {
 "todos": '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/><path d="M19 15.5l.7 1.8 1.8.7-1.8.7-.7 1.8-.7-1.8-1.8-.7 1.8-.7z"/>',
 "bodas": '<circle cx="9" cy="14.5" r="5"/><circle cx="15" cy="14.5" r="5"/><path d="M7.5 6.5h3L9 9zM7.5 6.5l1.5-2 1.5 2"/>',
 "xv": '<path d="M3 8l4.5 4L12 5l4.5 7L21 8l-2 11H5z"/><circle cx="12" cy="14.5" r="1.3"/>',
 "infantiles": '<ellipse cx="12" cy="9" rx="5.5" ry="6.5"/><path d="M12 15.5l-1.2 1.7h2.4zM12 17.2c0 2-2.5 1.8-2.5 4"/><path d="M9.5 6.5a3 3 0 0 1 2-1.8"/>',
 "bautizos": '<path d="M3.5 13.5c3.2 0 5.5-2.4 6.5-5.5 1 3 3.3 4.2 6 4.2l4.5-3.2-1.3 5c-1.2 3.6-4.6 6-8.7 6H6.3L3.5 21z"/><circle cx="17.5" cy="9.8" r=".6"/>',
 "cumpleanos": '<path d="M4 20.5h16v-7.5H4z"/><path d="M4 16c2.2 1.6 4.2 1.6 6 0s3.8-1.6 6 0 3.6 1.6 4 0"/><path d="M12 13V9.5"/><path d="M12 7.5c-1.3-.9-.6-2.8 0-4 .6 1.2 1.3 3.1 0 4z"/>',
 "graduaciones": '<path d="M2 9.5l10-5 10 5-10 5z"/><path d="M6 11.5V16c3.5 2.4 8.5 2.4 12 0v-4.5"/><path d="M22 9.5v5"/>',
 "empresariales": '<rect x="3" y="7" width="18" height="13" rx="2.5"/><path d="M8.5 7V5.5a2 2 0 0 1 2-2h3a2 2 0 0 1 2 2V7M3 13h18M11 13v2h2v-2"/>',
 "posadas": '<path d="M12 2.5l1.6 4.3 4.6-1.1-2.3 4.1 4.1 2.4-4.6 1 .6 4.7L12 14.8l-4 3.1.6-4.7-4.6-1 4.1-2.4-2.3-4.1 4.6 1.1z"/><path d="M9 18.5l-1 3M12 17.5v4M15 18.5l1 3"/>',
 "pin": '<path d="M12 21.5s-7-6.2-7-11.5a7 7 0 0 1 14 0c0 5.3-7 11.5-7 11.5z"/><circle cx="12" cy="10" r="2.6"/>',
 "corazon": '<path d="M12 20s-8-4.8-8-10.5A4.5 4.5 0 0 1 12 6.6a4.5 4.5 0 0 1 8 2.9C20 15.2 12 20 12 20z"/>',
 "calendario": '<rect x="3" y="5" width="18" height="16" rx="2.5"/><path d="M3 10h18M8 3v4M16 3v4"/><circle cx="8" cy="14.5" r=".9"/><circle cx="12" cy="14.5" r=".9"/><circle cx="16" cy="14.5" r=".9"/>',
 "whatsapp": '<path d="M4 20.5l1.4-4.2A8.3 8.3 0 1 1 8.4 19z"/><path d="M9 8.6c-.3 2.9 3 6.2 6.3 6.3l1.2-1.4-1.9-1-1 .9c-1.1-.4-2.4-1.7-2.8-2.8l.9-1-1-1.9z"/>',
 "facebook": '<path d="M14.5 21v-7.5h2.8l.5-3.4h-3.3V8.2c0-1 .4-1.7 1.8-1.7h1.6v-3a20 20 0 0 0-2.4-.1c-2.6 0-4.3 1.5-4.3 4.4v2.3H8.3v3.4h2.9V21"/>',
 "google": '<path d="M20.5 12.2c0-.6-.1-1.2-.2-1.8H12v3.4h4.8a4.2 4.2 0 0 1-1.8 2.7 6 6 0 1 1 .4-9l2.4-2.4A9.4 9.4 0 1 0 21.4 12z"/>',
 "estrella": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>',
 "tel": '<path d="M5.5 3.5h3.3l1.8 4.6-2.3 1.4a11 11 0 0 0 6.2 6.2l1.4-2.3 4.6 1.8v3.3a2 2 0 0 1-2.1 2A16.6 16.6 0 0 1 3.5 5.6a2 2 0 0 1 2-2.1z"/>',
 "ruta": '<path d="M3.5 11l17-7.5-7.5 17-1.9-7.6z"/>',
 "verificado": '<path d="M12 2.5l2.3 1.7 2.9-.1.9 2.7 2.4 1.7-.9 2.7.9 2.7-2.4 1.7-.9 2.7-2.9-.1L12 21.5l-2.3-1.7-2.9.1-.9-2.7-2.4-1.7.9-2.7-.9-2.7 2.4-1.7.9-2.7 2.9.1z"/><path d="M8.7 12.2l2.3 2.3 4.4-4.6"/>',
 "camara": '<path d="M3.5 8h3.4l1.8-2.8h6.6L17.1 8h3.4v12h-17z"/><circle cx="12" cy="13.8" r="3.6"/>',
 "usuarios": '<circle cx="9" cy="8" r="3.4"/><path d="M2.8 20a6.2 6.2 0 0 1 12.4 0"/><path d="M15.5 4.8a3.4 3.4 0 0 1 0 6.4M18 14.2A6.2 6.2 0 0 1 21.2 20"/>',
 "buscar": '<circle cx="11" cy="11" r="7"/><path d="M20.5 20.5l-4.6-4.6"/>',
 "flecha": '<path d="M5 12h14M13.5 6l6 6-6 6"/>',
 "candado": '<rect x="5" y="10.5" width="14" height="10.5" rx="2.5"/><path d="M8.3 10.5V7.4a3.7 3.7 0 0 1 7.4 0v3.1"/><circle cx="12" cy="15.6" r="1.2"/>',
 "instagram": '<rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r=".9"/>',
 "compartir": '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/>',
 "chispa": '<path d="M12 4v4M12 16v4M4 12h4M16 12h4M6.3 6.3l2.4 2.4M15.3 15.3l2.4 2.4M6.3 17.7l2.4-2.4M15.3 8.7l2.4-2.4"/>',
}
SPRITE = '<svg width="0" height="0" style="position:absolute" aria-hidden="true">' + "".join(
    f'<symbol id="i-{k}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{v}</symbol>' for k, v in ICONOS.items()) + "</svg>"
def ic(n, cls="ic"): return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{n}"/></svg>'

EVENTOS = [("Todos", "todos"), ("Posadas", "posadas"), ("Bodas", "bodas"), ("XV años", "xv"), ("Infantiles", "infantiles"),
           ("Bautizos", "bautizos"), ("Cumpleaños", "cumpleanos"), ("Graduaciones", "graduaciones"), ("Empresariales", "empresariales")]
EV_ICON = dict(EVENTOS); EV_ICON.update({"Empresarial": "empresariales", "Boda": "bodas", "Bautizo": "bautizos", "Aniversarios": "corazon", "Primera Comunión": "bautizos", "Eventos sociales": "todos", "Pool party": "chispa", "Baby shower": "infantiles", "Reuniones familiares": "usuarios"})

HEAD = """<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titulo}</title><meta name="description" content="{desc}"><link rel="canonical" href="{url}">{extra}
<meta property="og:type" content="website"><meta property="og:site_name" content="EnQentra"><meta property="og:image" content="{og}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta property="og:title" content="{titulo}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta name="theme-color" content="#1E1512">
<link rel="icon" href="/assets/marca.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css?v=13"></head>"""

NAV = """<header class="nav"><div class="wrap"><a href="/" class="logo" aria-label="EnQentra inicio">%s<span class="wm">en<b>q</b>entra</span><small>OAXACA</small></a>
<nav><a href="/#salones">Salones</a><a href="/#como">Cómo funciona</a><a href="/#duenos" class="cta">¿Tienes un salón?</a></nav></div></header>""" % MARCA

FOOT = """<footer><div class="wrap"><a href="/" class="logo">%s<span class="wm">en<b>q</b>entra</span></a>
<span>Salones, jardines y quintas para tu evento en Oaxaca · © 2026 EnQentra</span></div></footer>
<script>window.ENQ_WA="%s";</script><script src="/assets/app.js?v=17"></script></body></html>""" % (MARCA.replace("enqG","enqG2").replace("enqB","enqB2"), WA_VENTAS)

ADORNO = '<div class="navidad" aria-hidden="true"></div><div class="luces" aria-hidden="true"></div>'

def home():
    zonas = len({s["zona"] for s in SALONES})
    activos = [s for s in SALONES if s.get("activo") and s.get("fotos")]
    chips = "".join(f'<button class="chip{" on" if v=="0" else ""}" data-cap="{v}">{ic(i)}{n}</button>' for v, n, i in [("0","Todos","todos"),("50","Menos de 50","usuarios"),("100","Hasta 100","usuarios"),("150","Hasta 150","usuarios"),("999","Más de 150","usuarios")])
    alb = lambda s: "alberca" in (s["tipo"] + " " + s.get("descripcion", "") + " " + " ".join(t for _, t in s.get("datos", []))).lower()
    datos = json.dumps([{k: s.get(k) for k in ("slug", "nombre", "tipo", "zona", "eventos", "activo", "logo", "cap", "desde", "alta")} | {"foto": (s.get("fotos") or [None])[0], "alb": alb(s)} for s in SALONES], ensure_ascii=False)
    orden = ["salon-ensamble", "salon-los-magueyes", "jardin-de-ale", "salon-alberca-emilio", "el-recreo-jardin"]
    hero = sorted(activos, key=lambda s: orden.index(s["slug"]) if s["slug"] in orden else 99)[:6]
    slides = "".join(f'<figure class="slide{" on" if i==0 else ""}" data-n="{e(s["nombre"])}" data-z="{e(s["zona"])}" data-u="/{s["slug"]}/"><img src="{e(s["fotos"][0])}" alt="{e(s["nombre"])}" {"" if i==0 else "loading=\"lazy\""}></figure>' for i, s in enumerate(hero))
    paso = lambda n, i, t, p: f'<div class="paso"><span class="pn">0{n}</span>{ic(i)}<h4>{t}</h4><p>{p}</p></div>'
    caps = "".join(f'<option value="{v}">{t}</option>' for v, t in [("0", "Cualquier capacidad"), ("50", "Hasta 50 personas"), ("100", "50 a 100 personas"), ("200", "100 a 200 personas"), ("999", "Más de 200 personas")])
    cuerpo = f"""<body data-pagina="home">{SPRITE}{NAV}
<section class="hero3"><div class="arcos" aria-hidden="true"><i></i><i></i><i></i></div><div class="wrap">
<span class="h3-tag">{ic("posadas","ic mini")} Temporada de posadas · aparta tu fecha</span>
<h1>Encuentra el lugar para tu <em class="gira"><span>posada</span></em> en Oaxaca</h1>
<form class="buscador b3" onsubmit="return false">{ic("buscar")}<input id="q" placeholder="Busca salón o zona: Xoxo, Etla…" autocomplete="off"><button id="buscar">Buscar</button></form>
<div class="rapidos"><button type="button" class="rap" data-rap="alb">{ic("chispa")}<span>Con alberca</span></button><button type="button" class="rap" data-rap="jardin">{ic("todos")}<span>Jardines</span></button><button type="button" class="rap" data-rap="c100">{ic("usuarios")}<span>Menos de 100</span></button><button type="button" class="rap" data-rap="c150">{ic("usuarios")}<span>Más de 150</span></button><button type="button" class="rap" data-rap="precio">{ic("calendario")}<span>Con precio</span></button></div>
<p class="h3-stats"><b>{len([x for x in SALONES if x.get("activo")])}</b> salones con fotos · <b>{zonas}</b> zonas</p>
</div></section>
<div class="busca-fija" hidden><button type="button">{ic("buscar","ic mini")}Busca salón o zona</button></div>

<section class="directorio" id="salones"><div class="wrap">
<div class="dir-top"><div><span class="kicker">Directorio</span><h2 class="titulo">¿Cuántos invitados tendrás?</h2><p class="sub">Filtra por capacidad y zona. Guarda tus favoritos con {ic("corazon","ic mini")}.</p></div>
<div class="selects"><label class="sel">{ic("pin")}<select id="zona" aria-label="Zona"><option value="Todas">Todas las zonas</option></select></label></div></div>
<div class="tabs-sec"><a class="on" href="#salones">{ic("todos","ic mini")}Salones</a><a href="#servicios">{ic("chispa","ic mini")}Servicios</a></div>
<div class="filtros">{chips}</div>
<div id="filas"></div>
<p class="conteo" id="conteo"></p>
<div class="grid" id="grid"></div>
<div id="mas" class="mas"><h3 class="titulo-s">Más salones en Oaxaca</h3><p class="sub">Perfiles básicos. Pregunta disponibilidad directo al salón.</p><div class="lista" id="lista"></div></div>
</div></section>

<section class="servicios" id="servicios"><div class="wrap">
<span class="kicker">Servicios</span><h2 class="titulo">Todo para tu evento</h2><p class="sub">DJs, decoración, mobiliario y más proveedores de Oaxaca, en un solo lugar.</p>
{servs_home()}
<div class="prov-cta"><div><b>¿Das servicios para eventos?</b><span>Aparece aquí y en los perfiles de los salones.</span></div><a class="btn rosa" data-ventas-s target="_blank" rel="noopener">{ic("whatsapp")}Anúnciate aquí</a></div>
</div></section>

<section class="como" id="como"><div class="wrap">
<span class="kicker">Cómo funciona</span><h2 class="titulo">Tu evento, en tres pasos.</h2>
<div class="pasos">{paso(1,"buscar","Explora","Fotos reales, capacidad y precios de cada lugar. Guarda los que te gusten.")}
{paso(2,"calendario","Elige tu fecha","Marca el día en el calendario del salón, tu tipo de evento y cuántos invitados esperas.")}
{paso(3,"whatsapp","Pregunta directo","Te abrimos WhatsApp con el mensaje listo. El salón te responde con paquetes y precios.")}</div></div></section>

<section class="duenos" id="duenos"><div class="wrap grid2">
<div><span class="kicker claro">Para salones</span><h2 class="titulo">¿Tienes un salón?<br><em>Que te encuentren.</em></h2>
<ul><li>{ic("camara")}Tu página con galería de fotos, ubicación y reseñas de Google.</li>
<li>{ic("calendario")}Calendario de fechas ocupadas: deja de contestar "¿tienen el 14?" mil veces.</li>
<li>{ic("chispa")}Últimos eventos: presume cada boda, XV años y posada que hagas.</li>
<li>{ic("verificado")}Apareces arriba en el directorio, con tus fotos y tu capacidad.</li>
<li>{ic("whatsapp")}Los clientes te llegan directo a tu WhatsApp. Cero comisiones.</li></ul></div>
<div class="precio"><span class="tag">{ic("chispa","ic mini")} PERFIL COMPLETO</span>
<div class="monto">Activa tu perfil</div><p>Sube tus fotos, paquetes y fechas ocupadas, y recibe clientes directo en tu WhatsApp.</p>
<a class="btn blanco" data-ventas target="_blank" rel="noopener">{ic("whatsapp")}Quiero más información</a></div>
</div></section>
<button class="milista" aria-label="Mi lista">{ic("corazon")}<span>Mi lista</span><b>0</b></button>
<script>window.SALONES={datos};</script>
{FOOT}"""
    titulo = "EnQentra · Salones de eventos en Oaxaca: posadas, bodas, XV años, infantiles"
    desc = "Salones, jardines y quintas en Oaxaca con fotos reales, capacidad y precios. Elige tu fecha y pregunta directo por WhatsApp."
    return HEAD.format(titulo=e(titulo), desc=e(desc), url=DOMINIO + "/", extra="", og=DOMINIO + "/compartir.jpg?v=" + VER) + cuerpo

def prov_card(v):
    return f'''<a class="prov" href="/servicios/{v["slug"]}/"><img src="{e(v["fotos"][0])}" alt="{e(v["nombre"])}" loading="lazy"><div><small>{e(v["categoria"])}</small><b>{e(v["nombre"])}</b><span>{e(v["lema"])}</span></div></a>'''

def servs_home():
    cards = "".join(f'''<a class="card mini" href="/servicios/{v["slug"]}/"><div class="portada"><img class="foto" src="{e(v["fotos"][0])}" alt="{e(v["nombre"])}" loading="lazy">{f'<img class="logo-mini" src="{e(v["logo"])}" alt="">' if v.get("logo") else ""}</div><div class="info"><h3>{e(v["nombre"])}</h3><div class="zona">{e(v["categoria"])}</div><div class="linea">{e(v["lema"])}</div></div></a>''' for v in SERV_F)
    hay = {v["categoria"] for v in SERVICIOS}
    cuenta = lambda n: sum(v["categoria"] == n for v in SERVICIOS)
    cats = "".join((f'<a class="cat si" href="/servicios/c/{cslug(n)}/">' if n in hay else '<div class="cat">') + f'{ic(i)}<b>{n}</b><small>{(str(cuenta(n)) + (" proveedores" if cuenta(n) > 1 else " proveedor")) if n in hay else "Próximamente"}</small>' + ('</a>' if n in hay else '</div>') for i, n in CATS)
    return (f'<div class="fs-track serv-track">{cards}</div>' if cards else "") + f'<div class="cats">{cats}</div>'

def cslug(n):
    import unicodedata, re as _re
    t = unicodedata.normalize("NFKD", n.lower()).encode("ascii", "ignore").decode()
    return _re.sub(r"[^a-z0-9]+", "-", t).strip("-")

def tarjeta_sv(v):
    f = (v.get("fotos") or [None])[0]
    port = f'<img class="foto" src="{e(f)}" alt="{e(v["nombre"])}" loading="lazy">' if f else f'<div class="foto sin">{ic("camara")}</div>'
    return f'''<a class="card mini" href="/servicios/{v["slug"]}/"><div class="portada">{port}</div><div class="info"><h3>{e(v["nombre"])}</h3><div class="zona">{e(v["tipo"])} · {e(v["zona"])}</div></div></a>'''

def categoria(n):
    lista = sorted([v for v in SERVICIOS if v["categoria"] == n], key=lambda v: (not v.get("fotos"), v.get("alta", "") != ""))
    zonas = sorted({v["zona"] for v in lista})
    filtro = "".join(f'<button type="button" class="chip" data-z="{e(z)}">{e(z)}</button>' for z in zonas)
    cuerpo = f"""<body data-pagina="categoria">{SPRITE}{NAV}
<section class="p-cab"><div class="wrap"><div class="migas"><a href="/">Inicio</a> / <a href="/#servicios">Servicios</a> / {e(n)}</div>
<h1>{e(n)} en Oaxaca</h1><p class="lema">{len(lista)} proveedores para tu evento. Escríbeles directo por WhatsApp.</p>
<div class="zfiltro"><button type="button" class="chip on" data-z="">Todas las zonas</button>{filtro}</div></div></section>
<div class="wrap"><div class="grid cat-grid">{"".join(tarjeta_sv(v).replace('<a class="card mini"', f'<a data-zona="{e(v["zona"])}" class="card mini"', 1) for v in lista)}</div></div>
<style>.cat-grid{{margin:24px 0 60px}}.cat-grid .card.mini .foto{{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:14px;display:block}}.foto.sin{{display:grid;place-items:center;background:var(--linea,#eee);color:#999}}.zfiltro{{display:flex;gap:8px;overflow-x:auto;padding:12px 0 4px}}.zfiltro .chip{{white-space:nowrap;border:1px solid #ddd;background:#fff;border-radius:99px;padding:7px 14px;font:inherit;cursor:pointer}}.zfiltro .chip.on{{background:#2b1d16;color:#fff}}a.cat{{color:inherit;text-decoration:none}}</style>
<script>document.querySelector('.zfiltro').onclick=e=>{{const b=e.target.closest('.chip');if(!b)return;document.querySelectorAll('.zfiltro .chip').forEach(x=>x.classList.toggle('on',x===b));document.querySelectorAll('.cat-grid [data-zona]').forEach(c=>c.style.display=!b.dataset.z||c.dataset.zona===b.dataset.z?'':'none')}}</script>
{FOOT}"""
    return HEAD.format(titulo=e(f"{n} para eventos en Oaxaca | EnQentra"), desc=e(f"{n} para bodas, XV años y fiestas en Oaxaca. Encuentra proveedores y escríbeles directo por WhatsApp."), url=f"{DOMINIO}/servicios/c/{cslug(n)}/", extra="", og=f"{DOMINIO}/compartir.jpg?v=" + VER) + cuerpo

def og_ext(x):
    f = (x.get("fotos") or [""])[0]
    return f.split("=")[0] + "=w1200-h630-k-no" if f.startswith("http") else ""

def servicio(v):
    fotos = v["fotos"]; tel = "".join(c for c in v["tel"] if c.isdigit())
    msg = urllib.parse.quote(f'Hola, vi {v["nombre"]} en EnQentra (enqentramx.com) y quiero cotizar para mi evento.')
    items = "".join(f'<li>{ic("chispa")}<span>{e(x)}</span></li>' for x in v.get("items", []))
    fb = f'<a class="btn borde" href="{e(v["facebook"])}" target="_blank" rel="noopener">{ic("facebook")}Facebook</a>' if v.get("facebook") else ""
    salones = [x for x in SALONES if x.get("activo") and x.get("fotos")][:6]
    sal = "".join(f'''<a class="card mini" href="/{x["slug"]}/"><div class="portada"><img class="foto" src="{e(x["fotos"][0])}" alt="{e(x["nombre"])}" loading="lazy"></div><div class="info"><h3>{e(x["nombre"])}</h3><div class="zona">{e(x["zona"])}</div></div></a>''' for x in salones)
    logo = f'<img class="p-logo" src="{e(v["logo"])}" alt="Logo de {e(v["nombre"])}">' if v.get("logo") else ""
    meta = f'<div class="p-titulo">{logo}<div><h1>{e(v["nombre"])}</h1><p class="lema">{e(v["lema"])}</p></div></div><div class="p-meta"><span>{e(v["tipo"])}</span><span>{ic("pin","ic mini")}{e(v["zona"])}</span></div>'
    migas = f'<div class="migas"><a href="/">Inicio</a> / <a href="/#servicios">Servicios</a> / {e(v["categoria"])}</div>'
    if not fotos:  # perfil de muestra (sin activar)
        cabeza = f'<section class="p-hero"><div class="fondo"></div><div class="wrap">{migas}{meta}</div></section>'
        bloqueo = f'''<div class="dueno-banner"><div class="db-ic">{ic("verificado")}</div><div><h3>¿Este es tu negocio?</h3><p>Actívalo: sube tus fotos, paquetes y redes, y recibe clientes directo en tu WhatsApp.</p></div>
<a class="btn rosa" data-ventas target="_blank" rel="noopener">Activar mi perfil {ic("flecha","ic mini")}</a></div>
<div class="bloque"><div class="b-head"><h2>Galería</h2><span class="cuenta">{ic("candado","ic mini")}Bloqueada</span></div>
<div class="galeria bloqueada"><div></div><div></div><div></div><div></div><div></div>
<div class="candado">{ic("candado")}<b>Fotos próximamente</b><span>Se publican cuando el proveedor activa su perfil</span></div></div></div>'''
    else:
        cabeza = None; bloqueo = ""
    cuerpo = f"""<body data-pagina="servicio" data-cat="{e(v["categoria"])}" data-tipo="{e(v["tipo"])}">{SPRITE}{NAV}
{cabeza or f'''<section class="p-gal"><div class="pg-track n{min(len(fotos),5)}" id="pg">{"".join(f'<a href="{e(u)}" data-lb><img src="{e(u)}" alt="{e(v["nombre"])}, foto {i+1}"{"" if i == 0 else ' loading="lazy"'}></a>' for i, u in enumerate(fotos))}</div>
<span class="pg-cont"><b id="pg-n">1</b>/<span id="pg-t">{len(fotos)}</span></span><button class="pg-todas" type="button">{ic("camara","ic mini")}Ver las {len(fotos)} fotos</button></section>
<section class="p-cab"><div class="wrap"><div class="migas"><a href="/">Inicio</a> / <a href="/#servicios">Servicios</a> / {e(v["categoria"])}</div>
<div class="p-titulo">{f'<img class="p-logo" src="{e(v["logo"])}" alt="Logo de {e(v["nombre"])}">' if v.get("logo") else ""}<div><h1>{e(v["nombre"])}</h1><p class="lema">{e(v["lema"])}</p></div></div>
<div class="p-meta"><span>{e(v["tipo"])}</span><span>{ic("pin","ic mini")}{e(v["zona"])}</span></div></div></section>'''}
<div class="wrap p-cuerpo"><div>{bloqueo}
{f'<div class="bloque cotiza" id="cotiza"><div class="b-head"><h2>{e(v["cotiza"]["titulo"])}</h2><span class="cuenta">Precio estimado</span></div><div id="cz"></div></div><script>window.COTIZA={json.dumps(v["cotiza"], ensure_ascii=False)};window.PROV={json.dumps({"nombre": v["nombre"], "tel": tel}, ensure_ascii=False)};</script>' if v.get("cotiza") else ""}
<div class="bloque"><h2>Qué ofrecen</h2><ul class="incluye" id="sv-items">{items}</ul></div>
<div class="bloque"><h2>Sobre {e(v["nombre"])}</h2><p id="sobre-txt" class="corto">{e(v["descripcion"])}</p><button class="leer" type="button" hidden>Leer más</button></div>
</div>
<aside class="reserva"><div class="top"><span class="top-ic">{ic("whatsapp")}</span><div><h3>Cotiza sin compromiso</h3><p>Escríbeles directo por WhatsApp con la fecha y el número de invitados.</p></div></div>
<div class="cuerpo">{'<a class="btn rosa" href="#cotiza">' + ic("chispa") + '<span>' + e(v["cotiza"]["titulo"]) + ' y ve tu precio</span></a>' if v.get("cotiza") else ""}<a class="btn verde wa-sv" href="https://wa.me/{tel}?text={msg}" target="_blank" rel="noopener">{ic("whatsapp")}<span>Cotizar por WhatsApp</span></a>
<div class="acciones"><a class="btn borde" href="tel:+{tel}">{ic("tel")}Llamar</a>{fb}</div>
<p class="nota">EnQentra no cobra comisión. Tu mensaje llega directo al proveedor.</p></div></aside></div>
<section class="parecidos"><div class="wrap"><h2 class="titulo" style="font-size:2rem;margin-bottom:18px">Salones para tu evento</h2><div class="fs-track">{sal}</div></div></section>
<div class="barra-wa sv"><div><b>{e(v["nombre"])}</b><span>Respuesta directa del proveedor</span></div><a class="wa-sv" href="https://wa.me/{tel}?text={msg}" target="_blank" rel="noopener">{ic("whatsapp")}Cotizar</a></div>
{FOOT}"""
    titulo = f'{v["nombre"]} · {v["tipo"]} en {v["zona"]} | EnQentra'
    return HEAD.format(titulo=e(titulo), desc=e(v["descripcion"][:155]), url=f'{DOMINIO}/servicios/{v["slug"]}/', extra="", og=og_ext(v) or f'{DOMINIO}/servicios/{v["slug"]}/compartir.jpg?v=' + VER) + cuerpo

def lista(evs):
    evs = [x.lower().replace("xv años", "XV años") for x in evs]
    return ", ".join(evs[:-1]) + " y " + evs[-1] if len(evs) > 1 else evs[0]

def perfil(s, todos):
    activo = s.get("activo")
    tel_wa = "".join(c for c in s["tel"] if c.isdigit())
    lugar = s.get("mapa_q") or f'{s["lat"]},{s["lng"]}'
    mapa = 'https://maps.google.com/maps?' + urllib.parse.urlencode({'q': lugar, 'z': 16, 'output': 'embed'})
    q = {"api": 1, "query": s["nombre"] + " " + s["zona"] + " Oaxaca"}
    if s.get("pid"): q["query_place_id"] = s["pid"]
    resenas = "https://www.google.com/maps/search/?" + urllib.parse.urlencode(q)
    dq = {"api": 1, "destination": lugar}
    if s.get("pid"): dq["destination_place_id"] = s["pid"]
    como_llegar = "https://www.google.com/maps/dir/?" + urllib.parse.urlencode(dq)
    tipos = "".join(f"<option>{t}</option>" for t in ["Posada", "Boda", "XV años", "Fiesta infantil", "Bautizo", "Cumpleaños", "Graduación", "Evento empresarial", "Otro evento"])
    otros = [o for o in todos if o["slug"] != s["slug"] and (o["zona"] == s["zona"] or o["tipo"] == s["tipo"])][:3]
    if len(otros) < 3:
        otros += [o for o in todos if o["slug"] != s["slug"] and o not in otros][: 3 - len(otros)]
    tarjetas = "".join(f'''<a class="card" href="/{o["slug"]}/"><div class="portada portada-mini" data-seed="{o["slug"]}" data-nombre="{e(o["nombre"])}"><span class="tipo">{e(o["tipo"])}</span></div>
<div class="info"><h3>{e(o["nombre"])}</h3><div class="zona">{ic("pin","ic mini")}{e(o["zona"])}</div></div></a>''' for o in otros)
    evs = lista(s["eventos"])
    chips_ev = "".join(f"<span>{ic(EV_ICON.get(x,'todos'),'ic mini')}{e(x)}</span>" for x in s["eventos"])
    sello = ''
    fb = f'<a class="btn borde" href="{e(s["facebook"])}" target="_blank" rel="noopener">{ic("facebook")}Facebook</a>' if s.get("facebook") else ""
    if s.get("instagram"): fb += f'<a class="btn borde" href="{e(s["instagram"])}" target="_blank" rel="noopener">{ic("instagram")}Instagram</a>'

    if activo:
        f = s["fotos"]
        galeria = ""
        datos = "".join(f'<li>{ic(i)}<span>{e(t)}</span></li>' for i, t in s.get("datos", []))
        sobre = f'<div class="bloque"><h2>Qué ofrece este lugar</h2><ul class="incluye">{datos}</ul></div><div class="bloque"><h2>Sobre el lugar</h2><p id="sobre-txt" class="corto">{e(s["descripcion"])}</p><button class="leer" type="button" hidden>Leer más</button></div>'
        rec = "".join(f'''<article class="evento"><img src="{e(r["foto"])}" alt="{e(r["tipo"])} en {e(s["nombre"])}" loading="lazy">
<div><span class="ev-tipo">{ic(EV_ICON.get(r["tipo"],"todos"),"ic mini")}{e(r["tipo"])}</span><b>{e(r["texto"])}</b><small>{e(r["fecha"])}</small></div></article>''' for r in s.get("recientes", []))
        recientes = f'<div class="bloque" id="b-recientes"{"" if rec else " hidden"}><div class="b-head"><h2>Últimos eventos</h2><span class="cuenta">Actualizado por el salón</span></div><div class="eventos">{rec}</div></div>'
        resen = f'''<div class="bloque resenas"><div class="g"><div class="logoG">{ic("google")}</div><div><h2 style="margin:0">Reseñas en Google</h2>
<div class="estrellas">{ic("estrella")*5}</div><p>Opiniones reales de quienes ya celebraron aquí.</p></div></div>
<a class="btn borde" href="{e(resenas)}" target="_blank" rel="noopener">Leer reseñas {ic("flecha","ic mini")}</a></div>'''
        dueno = f'''<div class="bloque provs"><h2>Proveedores para tu evento</h2><p>Complementa tu evento en {e(s["zona"])} con estos proveedores de Oaxaca.</p><div class="prov-lista">{"".join(prov_card(v) for v in SERV_F[:4])}</div>
<a class="enlace" data-ventas-s target="_blank" rel="noopener">¿Das servicios para eventos? Anúnciate aquí {ic("flecha","ic mini")}</a></div>'''
    else:
        galeria = f'''<div class="bloque"><div class="b-head"><h2>Galería</h2><span class="cuenta">{ic("candado","ic mini")}Bloqueada</span></div>
<div class="galeria bloqueada"><div></div><div></div><div></div><div></div><div></div>
<div class="candado">{ic("candado")}<b>Fotos próximamente</b><span>Se publican cuando el salón activa su perfil</span></div></div></div>'''
        sobre = f'<div class="bloque"><h2>Sobre el lugar</h2><p>{e(s["nombre"])} es un {e(s["tipo"].lower())} en {e(s["zona"])}, Oaxaca, para {e(evs)}. Elige tu fecha en el calendario y pregunta directo al lugar por WhatsApp por precios, paquetes y capacidad.</p></div>'
        recientes = ""
        resen = f'''<div class="bloque resenas"><div class="g"><div class="logoG">{ic("google")}</div><div><h2 style="margin:0">Reseñas en Google</h2><p>Lee lo que dicen quienes ya celebraron aquí.</p></div></div>
<a class="btn borde" href="{e(resenas)}" target="_blank" rel="noopener">Ver reseñas {ic("flecha","ic mini")}</a></div>'''
        dueno = f'''<div class="dueno-banner"><div class="db-ic">{ic("verificado")}</div><div><h3>¿Este es tu salón?</h3><p>Actívalo: sube fotos, últimos eventos, Facebook y fechas ocupadas, y recibe clientes directo en tu WhatsApp.</p></div>
<a class="btn rosa" data-ventas target="_blank" rel="noopener">Activar mi salón {ic("flecha","ic mini")}</a></div>'''

    demo_banner = f'<div class="demo-banner">{ic("chispa","ic mini")} Así se ve un perfil completo en EnQentra · <a data-ventas target="_blank" rel="noopener">Quiero el mío</a></div>' if s.get("demo") else ""
    hero_bg = f'<img src="{e(s["fotos"][0])}" alt="" class="hero-img">' if activo else ""
    ld = {"@context": "https://schema.org", "@type": "EventVenue", "name": s["nombre"], "telephone": s["tel"],
          "address": {"@type": "PostalAddress", "streetAddress": s["direccion"], "addressRegion": "Oaxaca", "addressCountry": "MX"},
          "url": f'{DOMINIO}/{s["slug"]}/'}
    ld_tag = "" if s.get("demo") else f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
    titulo_html = f'''<div class="migas"><a href="/">Inicio</a> / <a href="/#salones">Salones en Oaxaca</a> / {e(s["zona"])}</div>
<div class="p-titulo">{f'<img class="p-logo" src="{e(s["logo"])}" alt="Logo de {e(s["nombre"])}">' if s.get("logo") else ""}<div><h1>{e(s["nombre"])}</h1>{f'<p class="lema">{e(s["lema"])}</p>' if s.get("lema") else ""}</div></div>
<div class="p-meta">{sello}<span>{e(s["tipo"])}</span><span>{ic("pin","ic mini")}{e(s["zona"])}</span></div>'''
    if activo:
        fotos = s["fotos"]
        clave = "".join(x for x in [f'<div>{ic("usuarios")}<b>{"Hasta " + str(s["cap"]) if s.get("cap") else "Pregunta"}</b><small>{"personas" if s.get("cap") else "capacidad"}</small></div>',
            f'<div>{ic("calendario")}<b>{"Desde $" + format(s["desde"], ",") if s.get("desde") else "Cotiza"}</b><small>{"por evento" if s.get("desde") else "por WhatsApp"}</small></div>',
            f'<div>{ic("pin")}<b>{e(s["zona"].split(",")[0])}</b><small>zona</small></div>'])
        cabeza = f'''<section class="p-gal"><div class="pg-track n{min(len(fotos),5)}" id="pg">{"".join(f'<a href="{e(u)}" data-lb><img src="{e(u)}" alt="{e(s["nombre"])}, foto {i+1}"{"" if i == 0 else ' loading="lazy"'}></a>' for i, u in enumerate(fotos))}</div>
<span class="pg-cont"><b id="pg-n">1</b>/<span id="pg-t">{len(fotos)}</span></span>
<div class="pg-acc"><button class="pg-btn" id="compartir" type="button" aria-label="Compartir">{ic("compartir")}</button><button class="pg-btn fav-perfil2" type="button" aria-label="Guardar">{ic("corazon")}</button></div>
<button class="pg-todas" type="button">{ic("camara","ic mini")}Ver las <span id="pg-t2">{len(fotos)}</span> fotos</button></section>
<section class="p-cab"><div class="wrap">{titulo_html}<div class="clave">{clave}</div><div class="p-evs">{chips_ev}</div></div></section>'''
    else:
        cabeza = f'''<section class="p-hero"><div class="fondo"></div><div class="wrap">{titulo_html}<div class="p-evs">{chips_ev}</div></div></section>'''
    cuerpo = f"""<body data-pagina="perfil">{SPRITE}{demo_banner}{NAV}
{cabeza}

<div class="wrap p-cuerpo"><div>
{sobre}{galeria}{recientes}
<div class="bloque"><h2>Ubicación</h2>
<div class="mapa"><iframe src="{e(mapa)}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" title="Mapa de {e(s["nombre"])}"></iframe></div>
<div class="dir"><span>{ic("pin","ic mini")}{e(s["direccion"])}</span><a class="btn borde" href="{e(como_llegar)}" target="_blank" rel="noopener">{ic("ruta")}Cómo llegar</a></div></div>
{resen}{dueno}
</div>

<aside class="reserva"><div class="top"><span class="top-ic">{ic("calendario")}</span><div><h3>¿Está libre tu fecha?</h3><p>{"Fechas ocupadas actualizadas por el salón." if activo else "Elige el día y pregunta directo al salón."}</p></div></div>
<div class="cuerpo">
<div class="cal-head"><button id="prev" type="button" aria-label="Mes anterior">‹</button><b id="mes"></b><button id="next" type="button" aria-label="Mes siguiente">›</button></div>
<div class="cal" id="cal"></div>
{'<div class="leyenda"><span><i class="lib"></i>Disponible</span><span><i class="ocu"></i>Ocupado</span></div>' if activo else ''}
<div class="campo"><label for="tipo">Tipo de evento</label><select id="tipo">{tipos}</select></div>
<div class="campo"><label for="inv">Invitados (aprox.)</label><input id="inv" type="number" min="10" step="10" placeholder="Ej. 150"></div>
<a class="btn verde" id="pedir" target="_blank" rel="noopener">{ic("whatsapp")}<span>Preguntar disponibilidad</span></a>
<div class="acciones"><a class="btn borde" href="tel:+{tel_wa}">{ic("tel")}Llamar</a>{fb}<button class="btn borde fav-perfil" type="button"></button></div>
<p class="nota">EnQentra no cobra comisión. Tu mensaje llega directo al salón.</p>
</div></aside></div>

<section class="parecidos"><div class="wrap"><h2 class="titulo" style="font-size:2rem;margin-bottom:22px">También te pueden gustar</h2><div class="grid">{tarjetas}</div></div></section>
<script>window.SALON={json.dumps({"slug": s["slug"], "nombre": s["nombre"], "tel": s["tel"], "cap": s.get("cap"), "ocupadas": s.get("ocupadas", [])}, ensure_ascii=False)};</script>
{ld_tag}
{FOOT}"""
    titulo = f'{s["nombre"]} · {s["tipo"]} en {s["zona"]}, Oaxaca | EnQentra'
    desc = f'{s["nombre"]}: {s["tipo"].lower()} en {s["zona"]}, Oaxaca, para {evs}. Revisa ubicación y pregunta por tu fecha.'
    extra = '<meta name="robots" content="noindex,nofollow">' if s.get("demo") else ""
    return HEAD.format(titulo=e(titulo), desc=e(desc), url=f'{DOMINIO}/{s["slug"]}/', extra=extra, og=og_ext(s) or f'{DOMINIO}/{s["slug"]}/compartir.jpg?v=' + VER) + cuerpo

def main():
    # Posadas: los lugares para adultos también reciben posadas
    for s in SALONES:
        if not s.get("activo") and s["tipo"] != "Salón infantil" and "Posadas" not in s["eventos"]:
            s["eventos"] = s["eventos"] + ["Posadas"]
    (PUB / "index.html").write_text(home(), encoding="utf-8")
    for s in SALONES + [DEMO]:
        d = PUB / s["slug"]; d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(perfil(s, SALONES), encoding="utf-8")
    (PUB / "d").mkdir(exist_ok=True)
    for s in SALONES:
        if s.get("activo"):
            (PUB / "d" / f'{s["slug"]}.json').write_text(json.dumps({k: s.get(k) for k in ("slug", "nombre", "tel", "fotos", "recientes", "ocupadas", "descripcion", "cap", "desde", "facebook", "instagram")}, ensure_ascii=False), encoding="utf-8")
    for v in SERVICIOS:
        (PUB / "d" / f'{v["slug"]}.json').write_text(json.dumps({"servicio": True, **{k: v.get(k) for k in ("slug", "nombre", "tel", "fotos", "descripcion", "facebook", "instagram", "items", "cotiza")}}, ensure_ascii=False), encoding="utf-8")
    (PUB / "d" / "_lista.json").write_text(json.dumps([{"slug": s["slug"], "nombre": s["nombre"], "tel": s["tel"], "pagado": s.get("pagado")} for s in SALONES if s.get("activo")], ensure_ascii=False), encoding="utf-8")
    for _, n in CATS:
        if any(v["categoria"] == n for v in SERVICIOS):
            d = PUB / "servicios" / "c" / cslug(n); d.mkdir(parents=True, exist_ok=True)
            (d / "index.html").write_text(categoria(n), encoding="utf-8")
    for v in SERVICIOS:
        d = PUB / "servicios" / v["slug"]; d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(servicio(v), encoding="utf-8")
    urls = [DOMINIO + "/"] + [f'{DOMINIO}/servicios/{v["slug"]}/' for v in SERVICIOS] + [f'{DOMINIO}/{s["slug"]}/' for s in SALONES]
    (PUB / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{u}</loc></url>" for u in urls) + "</urlset>", encoding="utf-8")
    (PUB / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /demo/\nDisallow: /panel/\nSitemap: {DOMINIO}/sitemap.xml\n", encoding="utf-8")
    print(f"OK: {len(SALONES)} perfiles + demo + home")

if __name__ == "__main__":
    main()
