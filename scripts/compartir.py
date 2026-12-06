"""EnQentra · genera public/<slug>/compartir.jpg (1200x630): la vista previa al mandar el enlace por WhatsApp/Facebook.
Uso: python3 scripts/compartir.py   (todos los perfiles + inicio). Requiere playwright + Chrome."""
import asyncio, json, pathlib, html as H

RAIZ = pathlib.Path(__file__).resolve().parent.parent
PUB = RAIZ / "public"
F = RAIZ / "scripts" / "fuentes"
SALONES = json.loads((RAIZ / "data" / "salones.json").read_text(encoding="utf-8"))
SERVICIOS = json.loads((RAIZ / "data" / "servicios.json").read_text(encoding="utf-8"))
DEMO = json.loads((RAIZ / "data" / "demo.json").read_text(encoding="utf-8"))
e = H.escape
MARCA = (RAIZ / "public" / "assets" / "marca.svg").read_text(encoding="utf-8")

CSS = f"""
@font-face{{font-family:B;font-weight:800;src:url('file://{F}/instrument-serif-latin-400-normal.woff2')}}
@font-face{{font-family:B;font-weight:600;src:url('file://{F}/instrument-serif-latin-400-normal.woff2')}}
@font-face{{font-family:D;font-weight:500;src:url('file://{F}/manrope-latin-500-normal.woff2')}}
@font-face{{font-family:D;font-weight:700;src:url('file://{F}/manrope-latin-700-normal.woff2')}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:630px;overflow:hidden;font-family:D;color:#F3EBDF;
 background:radial-gradient(700px 400px at 0% 100%,rgba(181,83,44,.35),transparent 60%),radial-gradient(700px 500px at 60% 120%,rgba(122,62,42,.45),transparent 60%),#1E1512;
 display:flex;gap:44px;padding:46px 46px 46px 60px;position:relative}}
.izq{{flex:1;display:flex;flex-direction:column;min-width:0}}
.marca{{display:flex;align-items:center;gap:14px}}
.logo{{display:flex;align-items:center;gap:12px}}
.logo svg{{width:52px;height:52px;filter:drop-shadow(0 6px 14px rgba(181,83,44,.45))}}
.wm{{font-family:D;font-weight:700;font-size:42px;letter-spacing:-2px;color:#fff;line-height:1}}
.wm b{{color:#E8A23B}}
.tag{{background:#E8A23B;color:#1E1512;font-weight:700;font-size:20px;letter-spacing:1.5px;padding:10px 16px;border-radius:99px}}
h1{{font-family:B;font-weight:400;font-size:{{fs}}px;line-height:.95;letter-spacing:-1px;margin-top:30px;color:#fff}}
.sub{{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-size:29px;margin-top:14px;opacity:.85;font-weight:500}}
.lema{{font-family:B;font-style:italic;font-size:42px;line-height:1.1;color:#E8A23B;margin-top:22px;max-height:94px;overflow:hidden;flex:none;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}}
.chips{{display:flex;flex-wrap:wrap;gap:10px;max-height:58px;overflow:hidden;flex:none;margin-top:24px}}
.chips span{{border:1.5px solid rgba(255,255,255,.3);padding:10px 20px;border-radius:99px;font-size:25px;font-weight:700}}
.cta{{margin-top:auto;display:inline-flex;align-self:flex-start;background:#25D366;color:#fff;font-weight:700;font-size:30px;padding:18px 30px;border-radius:99px}}
.pie{{display:flex;gap:22px;white-space:nowrap;margin-top:18px;font-size:28px;font-weight:700;opacity:.95;align-items:center}}
.pie svg{{width:30px;height:30px;vertical-align:-5px;margin-right:6px}}
.der{{width:430px;flex:none;position:relative}}
.foto{{width:100%;height:100%;border-radius:30px;overflow:hidden;border:4px solid #E8A23B;box-shadow:0 30px 60px rgba(0,0,0,.5)}}
.foto img,.foto svg{{width:100%;height:100%;object-fit:cover;display:block}}
.slogo{{position:absolute;left:-30px;bottom:30px;width:120px;height:120px;border-radius:50%;background:#fff;padding:5px;object-fit:contain;box-shadow:0 14px 30px rgba(0,0,0,.45)}}
"""
WA = '<svg viewBox="0 0 24 24" fill="none" stroke="#25D366" stroke-width="2"><path d="M4 20.5l1.4-4.2A8.3 8.3 0 1 1 8.4 19z"/></svg>'
PIN = '<svg viewBox="0 0 24 24" fill="none" stroke="#B5532C" stroke-width="2"><path d="M12 21.5s-7-6.2-7-11.5a7 7 0 0 1 14 0c0 5.3-7 11.5-7 11.5z"/><circle cx="12" cy="10" r="2.6"/></svg>'

def tel_bonito(t):
    d = "".join(c for c in t if c.isdigit())[-10:]
    if d[:2] in ("55","56","33","81"): return f"{d[:2]} {d[2:6]} {d[6:]}"
    return f"{d[:3]} {d[3:6]} {d[6:]}"

def pagina_salon(s):
    global MARCA
    foto = (s.get("fotos") or [None])[0]
    if foto and foto.startswith("/"):
        der = f'<div class="foto"><img src="file://{PUB}{foto}"></div>'
    else:
        der = f'<div class="foto" id="gen"></div>'
    logo = f'<img class="slogo" src="file://{PUB}{s["logo"]}">' if s.get("logo") else ""
    n = s["nombre"]; fs = 116 if len(n) <= 16 else 96 if len(n) <= 24 else 78
    evs = [x for x in s["eventos"] if x != "Posadas"][:3]
    cap = next((t for i, t in s.get("datos", []) if i == "usuarios"), "")
    sub = s["tipo"]
    lema = s.get("lema") or f'El lugar para tu próximo evento en {s["zona"]}'

    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS.replace('{fs}', str(fs))}</style></head><body>
<div class="izq"><div class="marca"><div class="logo">{MARCA}<span class="wm">en<b>q</b>entra</span></div><span class="tag">{"SERVICIOS PARA EVENTOS" if s.get("categoria") else "SALONES EN OAXACA"}</span></div>
<h1>{e(n)}</h1><p class="sub">{e(sub)}</p>
<p class="lema">“{e(lema)}”</p>
<span class="cta">{("Ver perfil y cotizar" if s.get("categoria") else "Ver fotos y preguntar fecha" if foto and foto.startswith("/") else "Ver salón y preguntar fecha")} →</span>
<div class="pie"><span>{WA}{tel_bonito(s["tel"])}</span><span>{PIN}{e(s["zona"])}</span></div></div>
<div class="der">{der}{logo}</div>
<script src="file://{PUB}/assets/app.js"></script>
<script>const g=document.getElementById('gen'); if(g) g.innerHTML=portada({json.dumps(s["slug"])},{json.dumps(n)});</script>
</body></html>"""

def pagina_inicio():
    s = next(x for x in SALONES if x.get("fotos"))
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS.replace('{fs}', '96')}</style></head><body>
<div class="izq"><div class="marca"><div class="logo">{MARCA}<span class="wm">en<b>q</b>entra</span></div><span class="tag">OAXACA</span></div>
<h1>El lugar para tu evento en Oaxaca.</h1><p class="sub">Salones, jardines y quintas en un solo lugar.</p>
<div class="chips"><span>Posadas</span><span>Bodas</span><span>XV años</span><span>Infantiles</span></div>
<span class="cta">Elige tu fecha y pregunta por WhatsApp →</span>
<div class="pie"><span>{PIN}enqentramx.com</span></div></div>
<div class="der"><div class="foto"><img src="file://{PUB}{s["fotos"][0]}"></div></div></body></html>"""

async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 1200, "height": 630})
        trabajos = [(PUB / "compartir.jpg", pagina_inicio())] + [(PUB / s["slug"] / "compartir.jpg", pagina_salon(s)) for s in SALONES + [DEMO]] + [(PUB / "servicios" / v["slug"] / "compartir.jpg", pagina_salon(v)) for v in SERVICIOS]
        tmp = RAIZ / "scripts" / "_og.html"
        for destino, htm in trabajos:
            tmp.write_text(htm, encoding="utf-8")
            await pg.goto(f"file://{tmp}"); await pg.wait_for_timeout(250)
            await pg.screenshot(path=str(destino), type="jpeg", quality=86)
        tmp.unlink(); await b.close()
    print(f"OK: {len(trabajos)} vistas previas")

if __name__ == "__main__":
    asyncio.run(main())
