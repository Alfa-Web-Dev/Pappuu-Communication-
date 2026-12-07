#!/usr/bin/env python3
"""Builds web/assets/library.html: a browsable gallery of every generated asset (SVG preview, PNG download link)."""
import os, json, html
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')); A = os.path.join(ROOT, 'web', 'assets')
man = json.load(open(os.path.join(A, 'manifest.json')))
LABEL = {'category-flat': 'Category icons (flat)', 'category-3d': 'Category icons (3D)', 'service-flat': 'Service icons (flat)', 'service-3d': 'Service icons (3D)',
         'glyph-navy-gold': 'Glyphs: navy and gold', 'glyph-emerald-mint': 'Glyphs: emerald and mint', 'glyph-royal-sky': 'Glyphs: royal and sky', 'avatar-people': 'Glyph avatars: people',
         'avatar-letters': 'Glyph avatars: letters', 'background': 'Backgrounds', 'object-3d': '3D objects', 'illustration': 'Illustrations', 'badge-status': 'Badges: status', 'badge-payment': 'Badges: payment',
         'badge-trust': 'Badges: trust', 'badge-contact': 'Badges: contact', 'badge-step': 'Badges: steps', 'badge-state': 'Badges: states', 'logo': 'Logos and social image'}
WIDE = {'background', 'illustration', 'logo'}
total = sum(len(v) for v in man.values())
o = ['<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Asset library | Pappu Communication</title><link rel="stylesheet" href="library.css"></head><body>',
     '<header><h1>Pappu Communication asset library</h1><p>%d original designs, each as SVG (scalable) and PNG (or JPG for backgrounds). Generated from code, so they can be recoloured and rebuilt. No stock photos or third-party artwork.</p><nav>%s</nav></header><main>' % (total, ''.join('<a href="#%s">%s <small>%d</small></a>' % (g, LABEL.get(g, g), len(v)) for g, v in man.items()))]
for g, names in man.items():
    o.append('<section id="%s"><h2>%s <small>%d</small></h2><div class="grid%s">' % (g, LABEL.get(g, g), len(names), ' wide' if g in WIDE else ''))
    for n in names:
        ext = 'jpg' if g == 'background' else 'png'
        o.append('<figure><img src="svg/%s/%s.svg" alt="%s" loading="lazy"><figcaption>%s<br><a href="svg/%s/%s.svg" download>SVG</a> <a href="png/%s/%s.%s" download>%s</a></figcaption></figure>' % (g, n, html.escape(n), html.escape(n), g, n, g, n, ext, ext.upper()))
    o.append('</div></section>')
o.append('</main></body></html>')
open(os.path.join(A, 'library.html'), 'w', encoding='utf-8').write('\n'.join(o))
open(os.path.join(A, 'library.css'), 'w', encoding='utf-8').write("""body{margin:0;font-family:system-ui,Arial,sans-serif;background:#f5f8fe;color:#0f1e45}header{background:linear-gradient(135deg,#0a1636,#2347b5);color:#fff;padding:32px 20px}header h1{margin:0 0 8px}header p{max-width:70ch;margin:0 0 16px;color:#d7e1fb}nav{display:flex;flex-wrap:wrap;gap:8px}nav a{color:#12295c;background:#ffb41f;border-radius:999px;padding:6px 12px;text-decoration:none;font-size:14px;font-weight:600}main{padding:20px;max-width:1400px;margin:0 auto}h2{margin:32px 0 12px}h2 small,nav small{opacity:.7;font-weight:400}.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(110px,1fr));gap:12px}.grid.wide{grid-template-columns:repeat(auto-fill,minmax(260px,1fr))}figure{margin:0;background:#fff;border:1px solid #d8e0f0;border-radius:14px;padding:10px;text-align:center}figure img{width:100%;height:auto;max-height:200px;object-fit:contain}figcaption{font-size:11px;color:#4a5a7d;word-break:break-all;margin-top:6px}figcaption a{color:#1f43ae;font-weight:600;margin:0 4px}""")
print('gallery of', total)
