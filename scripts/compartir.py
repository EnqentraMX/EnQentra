"""EnQentra · genera public/<slug>/compartir.jpg (1200x630): la vista previa al mandar el enlace por WhatsApp/Facebook.
Uso: python3 scripts/compartir.py   (todos los perfiles + inicio). Requiere playwright + Chrome."""
import asyncio, json, pathlib, html as H

RAIZ = pathlib.Path(__file__).resolve().parent.parent
PUB = RAIZ / "public"
F = RAIZ / "scripts" / "fuentes"
SALONES = json.loads((RAIZ / "data" / "salones.json").read_text(encoding="utf-8"))
DEMO = json.loads((RAIZ / "data" / "demo.json").read_text(encoding="utf-8"))
e = H.escape

CSS = f"""
@font-face{{font-family:B;font-weight:800;src:url('file://{F}/bricolage-grotesque-latin-800-normal.woff2')}}
@font-face{{font-family:B;font-weight:600;src:url('file://{F}/bricolage-grotesque-latin-600-normal.woff2')}}
@font-face{{font-family:D;font-weight:500;src:url('file://{F}/dm-sans-latin-500-normal.woff2')}}
@font-face{{font-family:D;font-weight:700;src:url('file://{F}/dm-sans-latin-700-normal.woff2')}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:630px;overflow:hidden;font-family:D;color:#fff;position:relative;background:#120B24}}
.bg{{position:absolute;inset:0}}.bg img,.bg svg{{width:100%;height:100%;object-fit:cover;display:block}}
.velo{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(18,11,36,.35) 0%,rgba(18,11,36,.15) 30%,rgba(18,11,36,.85) 72%,rgba(18,11,36,.97) 100%)}}
.top{{position:absolute;top:34px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:14px}}
.logo{{font-family:B;font-weight:800;font-size:40px;letter-spacing:-1.5px;display:flex;align-items:baseline;background:rgba(18,11,36,.75);padding:6px 20px 10px;border-radius:99px}}
.q{{display:inline-grid;place-items:center;width:46px;height:46px;border-radius:50%;background:#FF2E7E;color:#fff;font-size:34px;margin:0 2px;transform:translateY(8px) rotate(-8deg)}}
.tag{{background:#FFB21A;color:#120B24;font-weight:700;font-size:20px;letter-spacing:1.5px;padding:12px 18px;border-radius:99px}}
.centro{{position:absolute;left:60px;right:60px;bottom:46px;text-align:center;display:flex;flex-direction:column;align-items:center}}
.slogo{{width:120px;height:120px;border-radius:50%;background:#fff;padding:5px;object-fit:contain;box-shadow:0 14px 30px rgba(0,0,0,.5);margin-bottom:14px;border:4px solid #FFB21A}}
h1{{font-family:B;font-weight:800;font-size:{{fs}}px;line-height:.92;letter-spacing:-3px;text-shadow:0 6px 30px rgba(0,0,0,.6)}}
.datos{{display:flex;gap:14px;margin-top:20px;flex-wrap:wrap;justify-content:center}}
.datos span{{background:#FFB21A;color:#120B24;font-weight:700;font-size:28px;padding:10px 22px;border-radius:99px}}
.datos span.b{{background:rgba(255,255,255,.95)}}
.cta{{margin-top:20px;background:#25D366;color:#fff;font-weight:700;font-size:30px;padding:16px 34px;border-radius:99px;box-shadow:0 12px 30px rgba(37,211,102,.45)}}
"""
WA = '<svg viewBox="0 0 24 24" fill="none" stroke="#25D366" stroke-width="2"><path d="M4 20.5l1.4-4.2A8.3 8.3 0 1 1 8.4 19z"/></svg>'
PIN = '<svg viewBox="0 0 24 24" fill="none" stroke="#FF2E7E" stroke-width="2"><path d="M12 21.5s-7-6.2-7-11.5a7 7 0 0 1 14 0c0 5.3-7 11.5-7 11.5z"/><circle cx="12" cy="10" r="2.6"/></svg>'

def tel_bonito(t):
    d = "".join(c for c in t if c.isdigit())[-10:]
    return f"{d[:3]} {d[3:6]} {d[6:]}"

def pagina_salon(s):
    foto = (s.get("fotos") or [None])[0]
    bg = f'<img src="file://{PUB}{foto}">' if foto and foto.startswith("/") else ""
    logo = f'<img class="slogo" src="file://{PUB}{s["logo"]}">' if s.get("logo") else ""
    n = s["nombre"]; fs = 118 if len(n) <= 16 else 96 if len(n) <= 26 else 78
    cap = next((t for i, t in s.get("datos", []) if i == "usuarios"), "")
    datos = "".join(f'<span class="{c}">{e(x)}</span>' for x, c in [(cap, ""), ("📍 " + s["zona"], "b"), ("📲 " + tel_bonito(s["tel"]), "b")] if x.strip("📍📲 "))
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS.replace('{fs}', str(fs))}</style></head><body>
<div class="bg" id="bg">{bg}</div><div class="velo"></div>
<div class="top"><div class="logo">en<span class="q">Q</span>entra</div><span class="tag">SALONES EN OAXACA</span></div>
<div class="centro">{logo}<h1>{e(n)}</h1><div class="datos">{datos}</div><span class="cta">{"Ver fotos y preguntar por tu fecha" if bg else "Ver salón y preguntar por tu fecha"} →</span></div>
<script src="file://{PUB}/assets/app.js"></script>
<script>const g=document.getElementById('bg'); if(!g.innerHTML.trim()) g.innerHTML=portada({json.dumps(s["slug"])},{json.dumps(n)});</script>
</body></html>"""

def pagina_inicio():
    s = next(x for x in SALONES if x.get("fotos"))
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS.replace('{fs}', '104')}</style></head><body>
<div class="bg"><img src="file://{PUB}{s["fotos"][0]}"></div><div class="velo"></div>
<div class="top"><div class="logo">en<span class="q">Q</span>entra</div><span class="tag">OAXACA</span></div>
<div class="centro"><h1>El lugar para tu evento en Oaxaca</h1><div class="datos"><span>Posadas</span><span class="b">Bodas</span><span class="b">XV años</span><span class="b">Cumpleaños</span></div>
<span class="cta">Elige tu fecha y pregunta por WhatsApp →</span></div></body></html>"""

async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 1200, "height": 630})
        trabajos = [(PUB / "compartir.jpg", pagina_inicio())] + [(PUB / s["slug"] / "compartir.jpg", pagina_salon(s)) for s in SALONES + [DEMO]]
        tmp = RAIZ / "scripts" / "_og.html"
        for destino, htm in trabajos:
            tmp.write_text(htm, encoding="utf-8")
            await pg.goto(f"file://{tmp}"); await pg.wait_for_timeout(250)
            await pg.screenshot(path=str(destino), type="jpeg", quality=86)
        tmp.unlink(); await b.close()
    print(f"OK: {len(trabajos)} vistas previas")

if __name__ == "__main__":
    asyncio.run(main())
