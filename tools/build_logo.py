#!/usr/bin/env python3
"""Builds the brand kit from the owner's portrait: circular photo logo, favicon, PWA icons, OG image, lockup.
Source portrait is supplied by the owner (see SRC). Output goes to web/brand/ (not wiped by build_assets)."""
import os, sys, io, base64
from PIL import Image
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')); B = os.path.join(ROOT, 'web', 'brand')
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(B, 'pappu-kumar-original.jpg')
os.makedirs(B, exist_ok=True)
im = Image.open(SRC).convert('RGB')
if not os.path.exists(os.path.join(B, 'pappu-kumar-original.jpg')): im.save(os.path.join(B, 'pappu-kumar-original.jpg'), quality=90)
W, H = im.size
side = int(min(W, H) * 0.875); cx = W // 2; top = int(H * 0.015)
crop = im.crop((cx - side // 2, top, cx + side // 2, top + side))
crop.resize((720, 720), Image.LANCZOS).save(os.path.join(B, 'pappu-kumar.jpg'), quality=86, optimize=True)
small = crop.resize((240, 240), Image.LANCZOS); buf = io.BytesIO(); small.save(buf, 'JPEG', quality=84, optimize=True)
b64 = base64.b64encode(buf.getvalue()).decode()

def mark_svg(bg=None, scale=1.0):
    inner = ('<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2F5BD8"/><stop offset="1" stop-color="#12295C"/></linearGradient>'
             '<clipPath id="c"><circle cx="100" cy="100" r="79"/></clipPath></defs>'
             '<circle cx="100" cy="100" r="98" fill="url(#g)"/><circle cx="100" cy="100" r="86" fill="#fff"/>'
             '<image href="data:image/jpeg;base64,%s" x="21" y="21" width="158" height="158" clip-path="url(#c)" preserveAspectRatio="xMidYMid slice"/>'
             '<circle cx="100" cy="100" r="79" fill="none" stroke="#12295C" stroke-opacity=".12" stroke-width="2"/>'
             '<circle cx="164" cy="164" r="27" fill="#FFB41F" stroke="#fff" stroke-width="6"/>'
             '<path d="M155 177V152h11a8.5 8.5 0 010 17h-6" fill="none" stroke="#12295C" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>') % b64
    if bg:
        return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="200" height="200"><rect width="200" height="200" fill="%s"/><g transform="translate(%s %s) scale(%s)">%s</g></svg>' % (bg, 100 - 100 * scale, 100 - 100 * scale, scale, inner)
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="200" height="200">%s</svg>' % inner

open(os.path.join(B, 'logo-mark.svg'), 'w').write(mark_svg())
open(os.path.join(B, 'logo-mark-maskable.svg'), 'w').write(mark_svg('#12295C', .72))

from playwright.sync_api import sync_playwright
def shot(pg, html, path, w, h, transparent=True):
    pg.set_viewport_size({'width': w, 'height': h}); pg.set_content(html); pg.wait_for_timeout(250)
    pg.screenshot(path=path, omit_background=transparent, clip={'x': 0, 'y': 0, 'width': w, 'height': h})
FONT = '<style>body{margin:0;font-family:Poppins,Arial,sans-serif}</style>'
with sync_playwright() as p:
    br = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox']); pg = br.new_page()
    for n in (512, 192, 48, 32):
        shot(pg, '<body style="margin:0">%s</body>' % mark_svg().replace('width="200" height="200"', 'width="%d" height="%d"' % (n, n)), os.path.join(B, 'icon-%d.png' % n), n, n)
    shot(pg, '<body style="margin:0">%s</body>' % mark_svg('#12295C', .72).replace('width="200" height="200"', 'width="512" height="512"'), os.path.join(B, 'icon-maskable-512.png'), 512, 512, False)
    mk = mark_svg().replace('width="200" height="200"', 'width="220" height="220"')
    lock = FONT + ('<body style="margin:0;background:#fff;width:1100px;height:300px;display:flex;align-items:center;gap:32px;padding:0 40px;box-sizing:border-box">%s<div><div style="font-weight:700;font-size:92px;line-height:1;color:#12295C;letter-spacing:-2px">Pappu Communication</div>'
                   '<div style="font-weight:500;font-size:36px;color:#4a5a7d;margin-top:12px">गढ़वा चौक &nbsp;|&nbsp; सेवा ही हमारा संकल्प है</div></div></body>') % mk
    shot(pg, lock, os.path.join(B, 'logo-lockup.png'), 1100, 300, False)
    og = FONT + ('<body style="margin:0;width:1200px;height:630px;background:linear-gradient(135deg,#0A1636,#12295C 55%%,#2347B5);color:#fff;display:flex;align-items:center;gap:56px;padding:0 90px;box-sizing:border-box">%s<div><div style="font-weight:700;font-size:78px;line-height:1.05;letter-spacing:-2px">Pappu<br>Communication</div>'
                 '<div style="font-weight:500;font-size:34px;color:#FFD36B;margin-top:22px">Gadwa Chowk &nbsp;|&nbsp; 6201742826</div><div style="font-size:28px;color:#cfe0ff;margin-top:10px">Fast service. Better service.</div></div></body>') % mark_svg().replace('width="200" height="200"', 'width="330" height="330"')
    shot(pg, og, os.path.join(B, 'og-image.png'), 1200, 630, False)
    br.close()
print(sorted(os.listdir(B)))
