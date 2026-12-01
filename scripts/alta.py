"""Alta rápida: python3 scripts/alta.py ficha.json foto1 foto2 ... [--logo logo.png]
La ficha trae slug, nombre, tipo, zona, direccion, tel, eventos, facebook, descripcion, datos, (lat,lng | mapa_q).
Procesa fotos a webp, agrega/actualiza en data/salones.json (al inicio), genera sitio y vistas previas."""
import json, sys, pathlib, subprocess
from PIL import Image
R = pathlib.Path(__file__).resolve().parent.parent
args = sys.argv[1:]; ficha = json.loads(pathlib.Path(args.pop(0)).read_text(encoding="utf-8"))
logo = None
if "--logo" in args: i = args.index("--logo"); logo = args[i + 1]; del args[i:i + 2]
d = R / "public" / "img" / ficha["slug"]; d.mkdir(parents=True, exist_ok=True)
def guarda(src, nombre, tam):
    im = Image.open(src).convert("RGB"); im.thumbnail(tam); im.save(d / f"{nombre}.webp", "WEBP", quality=80)
    return f"/img/{ficha['slug']}/{nombre}.webp"
ficha["fotos"] = [guarda(f, f"f{n+1}", (1600, 1600)) for n, f in enumerate(args)]
if logo: ficha["logo"] = guarda(logo, "logo", (600, 600))
ficha.setdefault("pid", ""); ficha["activo"] = True
p = R / "data" / "salones.json"; datos = [s for s in json.loads(p.read_text(encoding="utf-8")) if s["slug"] != ficha["slug"]]
p.write_text(json.dumps([ficha] + datos, ensure_ascii=False, indent=1), encoding="utf-8")
subprocess.run([sys.executable, R / "scripts" / "build.py"], check=True)
subprocess.run([sys.executable, R / "scripts" / "compartir.py"], check=True)
print(f"Listo: https://enqentramx.com/{ficha['slug']}/")
