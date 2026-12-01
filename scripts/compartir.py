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
body{{width:1200px;height:630px;overflow:hidden;font-family:D;color:#FFF6EA;
 background:radial-gradient(700px 400px at 0% 100%,rgba(255,46,126,.35),transparent 60%),radial-gradient(700px 500px at 60% 120%,rgba(123,59,245,.45),transparent 60%),#120B24;
 display:flex;gap:44px;padding:46px 46px 46px 60px;position:relative}}
.izq{{flex:1;display:flex;flex-direction:column;min-width:0}}
.marca{{display:flex;align-items:center;gap:14px}}
.logo{{font-family:B;font-weight:800;font-size:38px;letter-spacing:-1.5px;display:flex;align-items:baseline}}
.q{{display:inline-grid;place-items:center;width:46px;height:46px;border-radius:50%;background:#FF2E7E;color:#fff;font-size:34px;margin:0 2px;transform:translateY(8px) rotate(-8deg)}}
.tag{{background:#FFB21A;color:#120B24;font-weight:700;font-size:17px;letter-spacing:1.5px;padding:8px 14px;border-radius:99px}}
h1{{font-family:B;font-weight:800;font-size:{{fs}}px;line-height:.95;letter-spacing:-2.5px;margin-top:34px;color:#fff}}
.sub{{font-size:26px;margin-top:14px;opacity:.85;font-weight:500}}
.chips{{display:flex;flex-wrap:wrap;gap:10px;margin-top:24px}}
.chips span{{border:1.5px solid rgba(255,255,255,.3);padding:8px 16px;border-radius:99px;font-size:20px;font-weight:700}}
.cta{{margin-top:auto;display:inline-flex;align-self:flex-start;background:#25D366;color:#fff;font-weight:700;font-size:24px;padding:16px 26px;border-radius:99px}}
.pie{{display:flex;gap:26px;margin-top:18px;font-size:22px;font-weight:700;opacity:.9;align-items:center}}
.pie svg{{width:24px;height:24px;vertical-align:-5px;margin-right:6px}}
.der{{width:470px;flex:none;position:relative}}
.foto{{width:100%;height:100%;border-radius:30px;overflow:hidden;border:4px solid #FFB21A;box-shadow:0 30px 60px rgba(0,0,0,.5)}}
.foto img,.foto svg{{width:100%;height:100%;object-fit:cover;display:block}}
.slogo{{position:absolute;left:-30px;bottom:30px;width:120px;height:120px;border-radius:50%;background:#fff;padding:5px;object-fit:contain;box-shadow:0 14px 30px rgba(0,0,0,.45)}}
"""
WA = '<svg viewBox="0 0 24 24" fill="none" stroke="#25D366" stroke-width="2"><path d="M4 20.5l1.4-4.2A8.3 8.3 0 1 1 8.4 19z"/></svg>'
PIN = '<svg viewBox="0 0 24 24" fill="none" stroke="#FF2E7E" stroke-width="2"><path d="M12 21.5s-7-6.2-7-11.5a7 7 0 0 1 14 0c0 5.3-7 11.5-7 11.5z"/><circle cx="12" cy="10" r="2.6"/></svg>'

def tel_bonito(t):
    d = "".join(c for c in t if c.isdigit())[-10:]
    return f"{d[:3]} {d[3:6]} {d[6:]}"

def pagina_salon(s):
    foto = (s.get("fotos") or [None])[0]
    if foto and foto.startswith("/"):
        der = f'<div class="foto"><img src="file://{PUB}{foto}"></div>'
    else:
        der = f'<div class="foto" id="gen"></div>'
    logo = f'<img class="slogo" src="file://{PUB}{s["logo"]}">' if s.get("logo") else ""
    n = s["nombre"]; fs = 84 if len(n) <= 16 else 70 if len(n) <= 24 else 58
    evs = [x for x in s["eventos"] if x != "Posadas"][:4]
    cap = next((t for i, t in s.get("datos", []) if i == "usuarios"), "")
    sub = " · ".join(x for x in [s["tipo"], cap] if x)
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS.replace('{fs}', str(fs))}</style></head><body>
<div class="izq"><div class="marca"><div class="logo">en<span class="q">Q</span>entra</div><span class="tag">SALONES EN OAXACA</span></div>
<h1>{e(n)}</h1><p class="sub">{e(sub)}</p>
<div class="chips">{"".join(f"<span>{e(x)}</span>" for x in evs)}</div>
<span class="cta">Ver salón y preguntar por tu fecha →</span>
<div class="pie"><span>{WA}{tel_bonito(s["tel"])}</span><span>{PIN}{e(s["zona"])}, Oaxaca</span></div></div>
<div class="der">{der}{logo}</div>
<script src="file://{PUB}/assets/app.js"></script>
<script>const g=document.getElementById('gen'); if(g) g.innerHTML=portada({json.dumps(s["slug"])},{json.dumps(n)});</script>
</body></html>"""

def pagina_inicio():
    s = next(x for x in SALONES if x.get("fotos"))
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS.replace('{fs}', '82')}</style></head><body>
<div class="izq"><div class="marca"><div class="logo">en<span class="q">Q</span>entra</div><span class="tag">OAXACA</span></div>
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
