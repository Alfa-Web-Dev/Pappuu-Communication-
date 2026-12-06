# Pappu Communication

Digital platform for Pappu Communication, Gadwa Chowk: public customer website plus a private admin dashboard.

- Phone: 6201742826
- Email: pappu.communication.csc@gmail.com

Status: Stage 1 (planning) and Stage 2 (design system) complete. See `docs/PRODUCT_PLAN.md` and `docs/DESIGN.md`. Open `design/preview.html` in a browser to see the design.

`data/services.seed.json` lists every service read from the business posters. Fees, documents and eligibility are intentionally empty until the owner verifies them.

## Public website (Stages 3 and 4)

Static site in `web/`. Open `web/index.html` through any web server (for example `python3 -m http.server` inside `web/`). Hindi and English, search, service pages, apply, track, FAQ, contact, dark mode, installable PWA.

- Online apply and tracking need the backend (Stage 5 and 6). Until `apiUrl` in `web/js/config.js` is set, the site says so and offers WhatsApp or a phone call instead.
- Only services whose poster text was clear are published (32 of 52). The rest stay hidden until the owner confirms them.
- Browser test: `tests/test_site.py` (needs Playwright and Chrome, server on port 8765).
