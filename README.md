# EnQentra — salones de eventos (Oaxaca)

Sitio estático para Cloudflare Workers (static assets).

- Datos: `data/salones.json`
- Generar páginas: `python3 scripts/build.py` → escribe en `public/`
- Deploy: Cloudflare conectado a este repo, rama `salones`. Config en `wrangler.jsonc`.
- WhatsApp de ventas: `ENQ.waVentas` en `public/assets/app.js`.
- Sitio anterior (tours) guardado en `legacy/tours.html`.
