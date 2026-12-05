import TOKENS from "./tokens.json";

const J = (d, st = 200, h = {}) => new Response(JSON.stringify(d), { status: st, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store", ...h } });
const sha = async t => [...new Uint8Array(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(t)))].map(b => b.toString(16).padStart(2, "0")).join("");
const quien = async req => { const t = (req.headers.get("authorization") || "").replace(/^Bearer\s+/i, "").trim(); return t ? TOKENS[await sha(t)] || null : null; };
const txt = (v, n) => typeof v === "string" ? v.trim().slice(0, n) : "";
const num = v => { const n = parseInt(v, 10); return Number.isFinite(n) && n > 0 && n < 1e7 ? n : null; };
const url = v => { const s = txt(v, 300); return /^https:\/\//.test(s) ? s : ""; };
const img = (v, slug) => { const s = txt(v, 200); return s.startsWith(`/api/img/${slug}/`) || s.startsWith(`/img/${slug}/`) ? s : ""; };

function limpia(d, slug) {
  return {
    fotos: (Array.isArray(d.fotos) ? d.fotos : []).map(u => img(u, slug)).filter(Boolean).slice(0, 8),
    recientes: (Array.isArray(d.recientes) ? d.recientes : []).map(r => ({ foto: img(r && r.foto, slug), tipo: txt(r && r.tipo, 40), texto: txt(r && r.texto, 90), fecha: txt(r && r.fecha, 30) })).filter(r => r.foto && r.texto).slice(0, 6),
    ocupadas: [...new Set((Array.isArray(d.ocupadas) ? d.ocupadas : []).filter(x => /^\d{4}-\d{2}-\d{2}$/.test(x)))].sort().slice(-400),
    descripcion: txt(d.descripcion, 1500),
    cap: num(d.cap), desde: num(d.desde),
    facebook: url(d.facebook), instagram: url(d.instagram),
    t: Date.now(),
    ...(d.servicio ? limpiaServ(d) : {}),
  };
}
const pr = v => { const n = Number(v); return Number.isFinite(n) && n >= 0 && n < 1e6 ? Math.round(n) : 0; };
function limpiaServ(d) {
  const c = d.cotiza && typeof d.cotiza === "object" ? d.cotiza : null;
  const it = x => ({ n: txt(x && x.n, 70), pp: pr(x && x.pp), p: pr(x && x.p), min: pr(x && x.min), on: !!(x && x.on), cant: !!(x && x.cant), txt: txt(x && x.txt, 50) });
  return {
    servicio: true,
    items: (Array.isArray(d.items) ? d.items : []).map(x => txt(x, 90)).filter(Boolean).slice(0, 14),
    cotiza: c ? {
      titulo: txt(c.titulo, 40) || "Arma tu pedido", inv: pr(c.inv) || 50, base_t: txt(c.base_t, 60), base_uno: !!c.base_uno,
      base: (Array.isArray(c.base) ? c.base : []).map(it).filter(x => x.n).slice(0, 30),
      elige: c.elige && Array.isArray(c.elige.opciones) ? { t: txt(c.elige.t, 60), max: Math.min(pr(c.elige.max) || 1, 60), opciones: c.elige.opciones.map(x => txt(x, 50)).filter(Boolean).slice(0, 80) } : undefined,
      extras: (Array.isArray(c.extras) ? c.extras : []).map(it).filter(x => x.n).slice(0, 30),
    } : undefined,
  };
}

export default {
  async fetch(req, env) {
    const u = new URL(req.url), p = u.pathname.split("/").filter(Boolean); // api, ...
    if (p[0] !== "api") return env.ASSETS.fetch(req);
    try {
      if (p[1] === "auth" && req.method === "POST") { const s = await quien(req); return s && s !== "__admin__" ? J({ slug: s }) : J({ error: "Enlace no válido" }, 401); }

      if (p[1] === "s" && p[2]) {
        const slug = p[2];
        if (req.method === "GET") return J(await env.PANEL.get("s:" + slug, "json"), 200, { "cache-control": "public, max-age=20" });
        if (req.method === "POST") {
          if (await quien(req) !== slug) return J({ error: "Sin permiso" }, 401);
          const viejo = (await env.PANEL.get("s:" + slug, "json")) || { fotos: [], recientes: [] };
          const nuevo = limpia(await req.json(), slug);
          await env.PANEL.put("s:" + slug, JSON.stringify(nuevo));
          const usadas = new Set([...nuevo.fotos, ...nuevo.recientes.map(r => r.foto)]);
          const sobran = [...viejo.fotos, ...viejo.recientes.map(r => r.foto)].filter(x => x.startsWith("/api/img/") && !usadas.has(x));
          await Promise.all(sobran.map(x => env.PANEL.delete("img:" + x.split("/").slice(3).join("/"))));
          const res = (await env.PANEL.get("resumen", "json")) || {};
          if (!nuevo.servicio) res[slug] = { foto: nuevo.fotos[0] || null, cap: nuevo.cap, desde: nuevo.desde };
          await env.PANEL.put("resumen", JSON.stringify(res));
          return J({ ok: true });
        }
      }

      if (p[1] === "ev" && req.method === "POST") {
        const { slug, t } = await req.json().catch(() => ({}));
        if (!/^[a-z0-9-]{2,60}$/.test(slug || "") || !["v", "wa", "d"].includes(t)) return J({ ok: false }, 400);
        const st = (await env.PANEL.get("stats", "json")) || {};
        const x = st[slug] || (st[slug] = { v: 0, wa: 0, d: 0 });
        const ahora = new Date().toISOString(), mes = ahora.slice(0, 7);
        x[t] = (x[t] || 0) + 1;
        if (t === "d") { x.d1 = x.d1 || ahora; x.dl = ahora; }
        else { x.m = x.m || {}; x.m[mes] = x.m[mes] || { v: 0, wa: 0 }; x.m[mes][t]++; }
        await env.PANEL.put("stats", JSON.stringify(st));
        return J({ ok: true });
      }
      if (p[1] === "stats") {
        if (await quien(req) !== "__admin__") return J({ error: "Sin permiso" }, 401);
        return J((await env.PANEL.get("stats", "json")) || {});
      }

      if (p[1] === "resumen") return J((await env.PANEL.get("resumen", "json")) || {}, 200, { "cache-control": "public, max-age=30" });

      if (p[1] === "img") {
        if (req.method === "POST") {
          const slug = await quien(req); if (!slug) return J({ error: "Sin permiso" }, 401);
          const tipo = req.headers.get("content-type") || "";
          if (!/^image\/(webp|jpeg)$/.test(tipo)) return J({ error: "Formato no válido" }, 400);
          const buf = await req.arrayBuffer(); if (buf.byteLength > 1_500_000) return J({ error: "Foto muy pesada" }, 413);
          const id = crypto.randomUUID().slice(0, 12);
          await env.PANEL.put(`img:${slug}/${id}`, buf, { metadata: { tipo } });
          return J({ url: `/api/img/${slug}/${id}` });
        }
        if (req.method === "GET" && p[2] && p[3]) {
          const { value, metadata } = await env.PANEL.getWithMetadata(`img:${p[2]}/${p[3]}`, "arrayBuffer");
          if (!value) return new Response("No encontrada", { status: 404 });
          return new Response(value, { headers: { "content-type": (metadata && metadata.tipo) || "image/webp", "cache-control": "public, max-age=31536000, immutable" } });
        }
      }
      return J({ error: "No encontrado" }, 404);
    } catch (e) { return J({ error: "Error del servidor" }, 500); }
  },
};
