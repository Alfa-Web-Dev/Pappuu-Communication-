# Pappu Communication

Digital platform for Pappu Communication, Gadwa Chowk: public customer website plus a private admin dashboard.

- Phone: 6201742826
- Email: pappu.communication.csc@gmail.com

Status: Stage 1 (planning) and Stage 2 (design system) complete. See `docs/PRODUCT_PLAN.md` and `docs/DESIGN.md`. Open `design/preview.html` in a browser to see the design.

`data/services.seed.json` lists every service read from the business posters. Fees, documents and eligibility are intentionally empty until the owner verifies them.

## Public website

Static, bilingual (Hindi and English) multi-page site in `web/`: home, services, 32 service pages, apply, track, about, FAQ, contact, privacy, 404. Dark mode, installable PWA.

- View locally: `cd web && python3 -m http.server 8000`. On GitHub Pages the repository root forwards to `web/`.
- Rebuild pages: `python3 tools/build_site.py`. Rebuild assets: `python3 tools/build_assets.py` then `python3 tools/build_gallery.py`.
- Asset library (490 designs, SVG and PNG): `web/assets/library.html`.
- Online apply and tracking need the backend. Until `apiUrl` in `web/js/config.js` is set, forms explain this and offer WhatsApp or a phone call.
- Only services whose poster text was clear are published (32 of 52).
- Browser test: `tests/test_site.py` (needs Playwright and Chrome, server on port 8765).


## Update (Dec 7)
Site redesigned (white premium theme, no dark mode, no Apply/Track). Contact form backend: `apps-script/Code.gs` (mock-tested only; deploy per `docs/APPS_SCRIPT_SETUP.md`). Logo kit: `tools/build_logo.py`. Tests: `python3 -I tests/test_site.py`, `node tests/test_apps_script.js`.
