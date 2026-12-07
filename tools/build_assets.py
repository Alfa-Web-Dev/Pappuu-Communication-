#!/usr/bin/env python3
"""Generates the Pappu Communication asset library (SVG + PNG) from code.
Run: python3 tools/build_assets.py   (needs Playwright + Chrome for the PNG step; --svg-only skips it)"""
import os, sys, json, random, math, base64, shutil
sys.path.insert(0, os.path.dirname(__file__))
from glyphs import glyph, GLYPHS

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
OUT = os.path.join(ROOT, 'web', 'assets')
assets = []

def add(group, name, svg, w, h, pw=256):
    if group == 'illustration': pw = 800
    assets.append(dict(group=group, name=name, svg=svg, w=w, h=h, pw=pw))

def doc(w, h, body, defs=''):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d">' % (w, h, w, h)
            + ('<defs>%s</defs>' % defs if defs else '') + body + '</svg>')

def lg(id_, c1, c2, x1=0, y1=0, x2=1, y2=1):
    return '<linearGradient id="%s" x1="%s" y1="%s" x2="%s" y2="%s"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>' % (id_, x1, y1, x2, y2, c1, c2)

# ---------- Palette ----------
NAVY, ROYAL, GOLD, SAFFRON, EMERALD, CORAL, TEAL, VIOLET, ROSE = '#12295C', '#2347B5', '#FFB41F', '#F5821F', '#0E8A5B', '#E5484D', '#0E9AA7', '#6A4CD8', '#D6409F'
CATS = {
 'identity': ('#2F5BD8', '#12295C', '#0A1A40', 'id_card', 'Identity and cards', 'पहचान एवं कार्ड'),
 'certificates': ('#FFB41F', '#E8610C', '#9A3E06', 'cert', 'Certificates', 'प्रमाणपत्र'),
 'travel_police': ('#8A6CF0', '#4B2FB0', '#2E1B78', 'shield', 'Passport and police', 'पासपोर्ट एवं पुलिस'),
 'transport': ('#22C1D1', '#0A7C8A', '#065461', 'wheel', 'Transport', 'परिवहन'),
 'labour_pf': ('#2BC57B', '#0B7A4B', '#065233', 'helmet', 'Labour, PF and jobs', 'श्रम, पीएफ एवं रोजगार'),
 'pension': ('#F67C9C', '#C0285E', '#80163F', 'elder', 'Pension', 'पेंशन'),
 'farmer': ('#8CC63F', '#3F7D0C', '#295205', 'wheat', 'Farmer services', 'किसान सेवाएं'),
 'land_revenue': ('#D9814F', '#8A3B1B', '#5A2410', 'map', 'Land and revenue', 'भूमि एवं राजस्व'),
 'printing': ('#4DAEFF', '#1565C0', '#0B3F82', 'printer', 'Printing and documents', 'प्रिंटिंग एवं दस्तावेज'),
 'banking': ('#F5686D', '#B8232B', '#7E1219', 'bank', 'Banking and money', 'बैंकिंग एवं धन'),
 'bills_travel': ('#2ED3BF', '#0B7F72', '#07544B', 'bolt', 'Bills and tickets', 'बिल एवं टिकट'),
 'online_forms': ('#6F84E6', '#2F3F9E', '#1E2A6B', 'form', 'Online forms and jobs', 'ऑनलाइन फॉर्म एवं नौकरी'),
 'other': ('#8B97AE', '#46536D', '#2D374A', 'grid', 'Other services', 'अन्य सेवाएं'),
}
SERVICE_GLYPH = {
 'passport': 'passport', 'pan_card': 'id_card', 'birth_certificate': 'cert', 'pcc': 'shield', 'identity_card': 'id_card',
 'driving_licence': 'wheel', 'police_verification': 'police', 'parimarjan': 'map', 'old_age_pension': 'elder',
 'general_online_work': 'globe', 'jharkhand_high_court': 'scales', 'photostat': 'copy', 'character_certificate': 'cert',
 'obc_ncl': 'cert', 'eshram_registration': 'helmet', 'process_pass': 'ticket', 'mcl_tata_application': 'briefcase',
 'letter_documents_pdf': 'doc', 'aadhaar_print': 'printer', 'pdf_print': 'doc', 'register_2': 'map', 'e_dham_card': 'id_card',
 'unreadable_tile_row5': 'doc', 'cs_file': 'folder', 'caste_receipt': 'receipt', 'building_receipt': 'house',
 'lpc_application': 'form', 'anumandal_card': 'id_card', 'pensioner_life_certificate': 'heart', 'pf_services': 'wallet',
 'passport_photo': 'camera', 'socio_economic_caste_census': 'users', 'logistics_services': 'truck', 'pension_ekyc': 'elder',
 'disability_card': 'wheelchair', 'labour_card': 'helmet', 'ews': 'coins', 'kisan_ekyc': 'wheat', 'swaniyojan': 'briefcase',
 'aadhaar_correction': 'edit', 'aadhaar_service': 'id_card', 'aeps_withdrawal': 'atm', 'money_transfer': 'transfer',
 'voter_card': 'ballot', 'ration_card': 'basket', 'kisan_registration': 'wheat', 'crop_insurance': 'umbrella',
 'electricity_bill': 'bolt', 'railway_ticket': 'train', 'mobile_recharge': 'phone', 'online_forms': 'form', 'other_services': 'grid',
}

# ---------- Tiles ----------
def accent(cat):
    return '#12295C' if cat == 'certificates' else '#FFD23F'

def tile_flat_body(g, c1, c2, uid, acc='#FFD23F'):
    defs = lg(uid, c1, c2)
    body = ('<rect x="6" y="6" width="116" height="116" rx="32" fill="url(#%s)"/>' % uid
            + '<path d="M6 40C6 22 20 6 38 6h52c-30 6-62 22-84 50z" fill="#fff" opacity=".16"/>'
            + '<g transform="translate(28.8 28.8) scale(1.1)">' + glyph(g, '#FFFFFF', acc, c2) + '</g>')
    return defs, body

def tile3d_body(g, c1, c2, dark, uid, acc='#FFD23F'):
    defs = (lg(uid, c1, c2) + lg(uid + 's', dark, c2, 0, 0, 0, 1)
            + '<filter id="%sf" x="-20%%" y="-20%%" width="140%%" height="150%%"><feDropShadow dx="0" dy="3" stdDeviation="2.5" flood-color="%s" flood-opacity=".55"/></filter>' % (uid, dark)
            + '<filter id="%sb" x="-30%%" y="-30%%" width="160%%" height="180%%"><feGaussianBlur stdDeviation="6"/></filter>' % uid)
    body = ('<ellipse cx="64" cy="128" rx="46" ry="7" fill="%s" opacity=".35" filter="url(#%sb)"/>' % (dark, uid)
            + '<rect x="8" y="24" width="112" height="100" rx="32" fill="url(#%ss)"/>' % uid
            + '<rect x="8" y="12" width="112" height="100" rx="32" fill="url(#%s)"/>' % uid
            + '<path d="M8 46C8 28 22 12 40 12h50c-30 6-62 22-84 52z" fill="#fff" opacity=".2"/>'
            + '<g transform="translate(26 24) scale(1.1)" filter="url(#%sf)">' % uid + glyph(g, '#FFFFFF', acc, c2) + '</g>')
    return defs, body

def place(body, x, y, size, rot=0, base=128):
    s = size / base
    return '<g transform="translate(%s %s) rotate(%s %s %s) scale(%s)">%s</g>' % (x, y, rot, size / 2, size / 2, s, body)

for cid, (c1, c2, dk, g, en, hi) in CATS.items():
    d, b = tile_flat_body(g, c1, c2, 'a', accent(cid)); add('category-flat', cid, doc(128, 128, b, d), 128, 128)
    d, b = tile3d_body(g, c1, c2, dk, 'a', accent(cid)); add('category-3d', cid, doc(128, 140, b, d), 128, 140)

seed = json.load(open(os.path.join(ROOT, 'data', 'services.seed.json'), encoding='utf-8'))
SVC = seed['services']
for s in SVC:
    c1, c2, dk = CATS[s['category']][:3]; g = SERVICE_GLYPH[s['id']]
    d, b = tile_flat_body(g, c1, c2, 'a', accent(s['category'])); add('service-flat', s['id'], doc(128, 128, b, d), 128, 128)
    d, b = tile3d_body(g, c1, c2, dk, 'a', accent(s['category'])); add('service-3d', s['id'], doc(128, 140, b, d), 128, 140)

# ---------- Duotone glyphs in 3 colourways ----------
WAYS = {'navy-gold': (NAVY, GOLD, '#FFFFFF'), 'emerald-mint': (EMERALD, '#8FE3C0', '#FFFFFF'), 'royal-sky': (ROYAL, '#7FB2FF', '#FFFFFF')}
for way, (P, A, D) in WAYS.items():
    for g in GLYPHS:
        add('glyph-' + way, g, doc(64, 64, glyph(g, P, A, D)), 64, 64)

# ---------- Avatars ----------
SKINS = ['#F6D5B8', '#EBBA93', '#D49C70', '#BC7C52', '#8E5B38', '#6A4228']
HAIRS = ['#17171B', '#2A1C13', '#47301F', '#6B4A2B', '#9A9AA0']
SHIRTS = ['#12295C', '#2347B5', '#0E8A5B', '#F5821F', '#6A4CD8', '#D6409F', '#0E9AA7', '#E5484D', '#FFB41F', '#46536D']
BGS = [('#FFE9B8', '#FFB41F'), ('#CFE0FF', '#7FB2FF'), ('#C9F2E0', '#4CC38A'), ('#FFD6E2', '#F67C9C'), ('#E3DBFF', '#9B84F0'), ('#CDEFF2', '#3FC3D0')]

def shade(hexc, f):
    h = hexc.lstrip('#'); r, g, b = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    return '#%02x%02x%02x' % tuple(max(0, min(255, int(v * f))) for v in (r, g, b))

def avatar_body(seed, uid):
    r = random.Random(seed)
    skin = r.choice(SKINS); hair = r.choice(HAIRS); style = r.randrange(6); shirt = r.choice(SHIRTS); bg = r.choice(BGS)
    female = style in (2, 3)
    stache = (not female) and style != 5 and r.random() < .45
    glasses = r.random() < .3
    sk2 = shade(skin, .86)
    defs = lg(uid, bg[0], bg[1]) + '<clipPath id="%sc"><circle cx="48" cy="48" r="48"/></clipPath>' % uid
    o = '<circle cx="48" cy="48" r="48" fill="url(#%s)"/><g clip-path="url(#%sc)">' % (uid, uid)
    if style == 2: o += '<path d="M26 46c-4-22 6-32 22-32s26 10 22 32l4 36H22z" fill="%s"/>' % hair
    o += '<path d="M8 100c0-21 17-31 40-31s40 10 40 31z" fill="%s"/>' % shirt
    o += '<rect x="41" y="55" width="14" height="20" rx="6" fill="%s"/><path d="M37 70l11 13 11-13z" fill="%s"/>' % (sk2, sk2)
    o += '<circle cx="30" cy="45" r="4.2" fill="%s"/><circle cx="66" cy="45" r="4.2" fill="%s"/><ellipse cx="48" cy="43" rx="18" ry="21" fill="%s"/>' % (skin, skin, skin)
    if style == 0: o += '<path d="M29 41c-2-17 8-25 19-25s21 8 19 25c-4-7-9-11-19-11s-15 4-19 11z" fill="%s"/>' % hair
    elif style == 1: o += '<path d="M29 43c-3-19 8-28 21-27 11 1 19 9 17 27-2-9-6-13-12-14-8 4-18 4-26 14z" fill="%s"/>' % hair
    elif style == 2: o += '<path d="M29 40c4-11 12-14 19-14s15 3 19 14c-6-4-12-6-19-6s-13 2-19 6z" fill="%s"/>' % hair
    elif style == 3: o += '<circle cx="48" cy="13" r="8.5" fill="%s"/><path d="M29 41c-2-17 8-25 19-25s21 8 19 25c-4-7-9-11-19-11s-15 4-19 11z" fill="%s"/>' % (hair, hair)
    elif style == 5: o += ''.join('<circle cx="%d" cy="%d" r="8" fill="%s"/>' % (x, y, hair) for x, y in ((32, 28), (41, 21), (51, 20), (61, 26), (66, 36), (28, 37)))
    o += '<circle cx="41" cy="44" r="2.2" fill="#1b1b1f"/><circle cx="55" cy="44" r="2.2" fill="#1b1b1f"/>'
    o += '<path d="M43 53q5 4.5 10 0" stroke="#8a3434" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
    if stache: o += '<path d="M40 50q8-4.500 16 0q-4 3.500-8 1.500q-4 2-8-1.500z" fill="%s"/>' % hair
    if glasses: o += '<circle cx="41" cy="44" r="6.500" fill="none" stroke="#2a2a30" stroke-width="1.800"/><circle cx="55" cy="44" r="6.500" fill="none" stroke="#2a2a30" stroke-width="1.800"/><path d="M47.500 44h1" stroke="#2a2a30" stroke-width="1.800"/>'
    o += '</g>'
    return defs, o

for i in range(72):
    d, b = avatar_body(1000 + i * 7, 'a'); add('avatar-people', 'person-%02d' % (i + 1), doc(96, 96, b, d), 96, 96)
LETTER_COLS = [(ROYAL, NAVY), (EMERALD, '#075C3C'), (SAFFRON, '#B84F06'), (VIOLET, '#3E2A94'), (ROSE, '#8C1F66'), (TEAL, '#086A73'), (CORAL, '#9E2227')]
for i, ch in enumerate('ABCDEFGHIJKLMNOPQRSTUVWXYZ'):
    c1, c2 = LETTER_COLS[i % len(LETTER_COLS)]
    b = '<circle cx="48" cy="48" r="48" fill="url(#a)"/><text x="48" y="64" text-anchor="middle" font-family="Baloo 2,Hind,Arial,Helvetica,sans-serif" font-weight="800" font-size="48" fill="#fff">%s</text>' % ch
    add('avatar-letters', 'letter-' + ch.lower(), doc(96, 96, b, lg('a', c1, c2)), 96, 96)

# ---------- Backgrounds ----------
PALS = [('#0B1A44', '#2347B5', '#FFB41F'), ('#0E8A5B', '#19B5C5', '#FFE08A'), ('#6A4CD8', '#2347B5', '#FF8FB1'),
        ('#F5821F', '#FFB41F', '#FFE9B8'), ('#12295C', '#0E9AA7', '#7CF0C8'), ('#D6409F', '#6A4CD8', '#FFB41F')]

def bg_svg(kind, pal, k):
    a, b, c = pal; W, H = 1600, 900
    rnd = random.Random(k * 31 + 7)
    defs = lg('g', a, b) + '<filter id="bl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="90"/></filter>'
    o = '<rect width="1600" height="900" fill="url(#g)"/>'
    if kind == 'mesh':
        for col, x, y, r in ((c, 1250, 180, 330), (b, 260, 700, 380), ('#FFFFFF', 800, 450, 220)):
            o += '<circle cx="%d" cy="%d" r="%d" fill="%s" opacity=".55" filter="url(#bl)"/>' % (x, y, r, col)
    elif kind == 'dots':
        defs += '<pattern id="p" width="48" height="48" patternUnits="userSpaceOnUse"><circle cx="8" cy="8" r="3.500" fill="#fff" opacity=".3"/></pattern>'
        o += '<rect width="1600" height="900" fill="url(#p)"/><circle cx="1350" cy="150" r="260" fill="%s" opacity=".45"/>' % c
    elif kind == 'waves':
        for i, op in enumerate((.18, .24, .32)):
            y = 520 + i * 110
            o += '<path d="M0 %d C300 %d 500 %d 800 %d S1300 %d 1600 %d V900H0z" fill="%s" opacity="%s"/>' % (y, y - 120, y + 90, y - 30, y - 110, y + 20, '#fff' if i < 2 else c, op)
    elif kind == 'rings':
        for i in range(8): o += '<circle cx="1280" cy="260" r="%d" fill="none" stroke="#fff" stroke-width="2" opacity="%.2f"/>' % (80 + i * 70, .32 - i * .03)
        o += '<circle cx="1280" cy="260" r="70" fill="%s" opacity=".85"/>' % c
    elif kind == 'burst':
        for i in range(24):
            ang = i * 15
            o += '<rect x="796" y="-200" width="8" height="620" rx="4" fill="%s" opacity="%.2f" transform="translate(0 450) rotate(%d 800 200) translate(0 -200)"/>' % ('#fff' if i % 2 else c, .10 if i % 2 else .16, ang)
        o += '<circle cx="800" cy="450" r="150" fill="%s" opacity=".35"/>' % c
    return doc(W, H, o, defs)

n = 0
for kind in ('mesh', 'dots', 'waves', 'rings', 'burst'):
    for pi, pal in enumerate(PALS):
        n += 1; add('background', '%s-%d' % (kind, pi + 1), bg_svg(kind, pal, n), 1600, 900, 960)

# ---------- 3D objects ----------
def coin_stack(c1, c2, c3, name):
    d = lg('c', c1, c2, 0, 0, 1, 1) + lg('r', c2, c3, 0, 0, 0, 1) + '<filter id="bl" x="-30%" y="-30%" width="160%" height="180%"><feGaussianBlur stdDeviation="5"/></filter>'
    o = '<ellipse cx="64" cy="118" rx="44" ry="7" fill="#000" opacity=".25" filter="url(#bl)"/>'
    for y in (92, 66, 40):
        o += '<path d="M20 %d v14 c0 8 20 14 44 14 s44-6 44-14 v-14z" fill="url(#r)"/><ellipse cx="64" cy="%d" rx="44" ry="15" fill="url(#c)"/><ellipse cx="64" cy="%d" rx="32" ry="10.5" fill="none" stroke="%s" stroke-width="2.5" opacity=".6"/>' % (y, y, y, c3)
    o += '<g transform="translate(64 40) scale(1 .36)"><path d="M-8 -12h17M-8 -4h17M-8 -12h6.5a6.500 6.500 0 010 14h-6.500l13 14" stroke="%s" stroke-width="3.200" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>' % c3
    add('object-3d', name, doc(128, 128, o, d), 128, 128, 320)

coin_stack('#FFE08A', '#F2A30F', '#9A6200', 'coins-gold'); coin_stack('#F2F5FA', '#B5BFD0', '#6B7690', 'coins-silver')
coin_stack('#7DE3B3', '#0E8A5B', '#075C3C', 'coins-emerald'); coin_stack('#8FB4FF', '#2347B5', '#0F2570', 'coins-royal')

def cube(g, cat, name):
    c1, c2, dk = CATS[cat][:3]
    d = lg('t', shade(c1, 1.12), c1) + lg('l', c1, c2, 0, 0, 0, 1) + lg('r', c2, dk, 0, 0, 0, 1) + '<filter id="bl" x="-30%" y="-30%" width="160%" height="180%"><feGaussianBlur stdDeviation="6"/></filter>'
    o = ('<ellipse cx="82" cy="150" rx="60" ry="9" fill="#000" opacity=".25" filter="url(#bl)"/>'
         '<polygon points="20,52 80,84 80,148 20,116" fill="url(#l)"/><polygon points="80,84 140,52 140,116 80,148" fill="url(#r)"/><polygon points="80,20 140,52 80,84 20,52" fill="url(#t)"/>'
         '<polygon points="80,20 140,52 80,84 20,52" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="1.5"/>'
         '<g transform="matrix(.9375 .5 -.9375 .5 80 20) translate(9.6 9.6) scale(.7)">' + glyph(g, '#FFFFFF', accent(cat), c2) + '</g>')
    add('object-3d', name, doc(160, 160, o, d), 160, 160, 320)

for g, cat in (('id_card', 'identity'), ('doc', 'printing'), ('shield', 'travel_police'), ('coins', 'certificates'), ('phone', 'bills_travel'), ('bank', 'banking')):
    cube(g, cat, 'cube-' + g)

def doc_stack(c1, c2, name):
    d = lg('a', c1, c2) + '<filter id="bl" x="-30%" y="-30%" width="160%" height="180%"><feGaussianBlur stdDeviation="6"/></filter>'
    o = '<ellipse cx="80" cy="148" rx="58" ry="8" fill="#000" opacity=".22" filter="url(#bl)"/>'
    for i, (dx, dy, rot) in enumerate(((0, 14, -8), (4, 6, 3), (0, 0, -2))):
        fill = '#FFFFFF' if i == 2 else ('#F1F5FD' if i == 1 else '#E3EAF8')
        o += '<g transform="translate(%d %d) rotate(%d 80 80)"><rect x="34" y="18" width="92" height="116" rx="10" fill="%s" stroke="#C9D4EC" stroke-width="1.5"/></g>' % (dx, dy, rot, fill)
    o += '<g transform="translate(0 0) rotate(-2 80 80)"><rect x="48" y="36" width="64" height="9" rx="4.500" fill="url(#a)"/><rect x="48" y="54" width="64" height="6" rx="3" fill="#CBD5EE"/><rect x="48" y="68" width="64" height="6" rx="3" fill="#CBD5EE"/><rect x="48" y="82" width="40" height="6" rx="3" fill="#CBD5EE"/><circle cx="102" cy="112" r="13" fill="url(#a)"/><path d="M96 112l5 5 8-10" stroke="#fff" stroke-width="3.500" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
    add('object-3d', name, doc(160, 160, o, d), 160, 160, 320)

doc_stack(ROYAL, NAVY, 'documents-blue'); doc_stack('#2BC57B', '#0B7A4B', 'documents-green'); doc_stack(GOLD, SAFFRON, 'documents-gold')

def phone3d(status, col, name):
    d = lg('a', ROYAL, NAVY) + lg('s', col, shade(col, .75)) + '<filter id="bl" x="-30%" y="-30%" width="160%" height="180%"><feGaussianBlur stdDeviation="7"/></filter>'
    o = ('<ellipse cx="82" cy="188" rx="50" ry="8" fill="#000" opacity=".25" filter="url(#bl)"/><g transform="rotate(-9 80 100)">'
         '<rect x="38" y="10" width="86" height="168" rx="20" fill="#0B1A44"/><rect x="43" y="16" width="76" height="156" rx="16" fill="#fff"/>'
         '<rect x="43" y="16" width="76" height="40" rx="16" fill="url(#a)"/><rect x="43" y="40" width="76" height="16" fill="url(#a)"/>'
         '<rect x="52" y="28" width="30" height="6" rx="3" fill="#fff" opacity=".9"/><rect x="52" y="39" width="46" height="5" rx="2.500" fill="#fff" opacity=".55"/>'
         '<rect x="52" y="66" width="58" height="10" rx="5" fill="#E3EAF8"/><rect x="52" y="84" width="58" height="10" rx="5" fill="#E3EAF8"/>'
         '<rect x="52" y="104" width="58" height="26" rx="13" fill="url(#s)"/>')
    if status == 'ok': o += '<path d="M72 117l6 6 11-13" stroke="#fff" stroke-width="3.500" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    else: o += '<circle cx="66" cy="117" r="5" fill="#fff"/><rect x="76" y="114" width="24" height="6" rx="3" fill="#fff"/>'
    o += '<rect x="52" y="142" width="58" height="22" rx="11" fill="#12295C"/><rect x="62" y="150" width="38" height="6" rx="3" fill="#fff" opacity=".85"/></g>'
    add('object-3d', name, doc(160, 200, o, d), 160, 200, 320)

phone3d('ok', '#1FB56F', 'phone-completed'); phone3d('wait', '#F5821F', 'phone-processing')

def card3d(kind, name):
    c1, c2 = {'id': (ROYAL, NAVY), 'pan': ('#4DAEFF', '#1565C0'), 'pay': ('#1B2540', '#0B1020')}[kind]
    d = lg('a', c1, c2) + '<filter id="bl" x="-30%" y="-30%" width="160%" height="180%"><feGaussianBlur stdDeviation="6"/></filter>'
    o = '<ellipse cx="84" cy="128" rx="62" ry="8" fill="#000" opacity=".25" filter="url(#bl)"/><g transform="rotate(-10 80 70)"><rect x="14" y="26" width="132" height="84" rx="14" fill="url(#a)"/><path d="M14 56c0-16 12-30 28-30h60c-40 6-70 22-88 50z" fill="#fff" opacity=".16"/>'
    if kind == 'pay':
        o += '<rect x="28" y="46" width="24" height="18" rx="4" fill="#FFD36B"/><path d="M28 55h24M40 46v18" stroke="#B8790A" stroke-width="1.500"/><rect x="28" y="82" width="62" height="6" rx="3" fill="#fff" opacity=".7"/><rect x="28" y="94" width="38" height="5" rx="2.500" fill="#fff" opacity=".4"/><circle cx="120" cy="90" r="9" fill="#E5484D"/><circle cx="130" cy="90" r="9" fill="#FFB41F" opacity=".9"/>'
    else:
        o += '<circle cx="46" cy="60" r="12" fill="#fff" opacity=".92"/><path d="M26 92c2-12 10-16 20-16s18 4 20 16z" fill="#fff" opacity=".92"/><rect x="82" y="46" width="46" height="7" rx="3.500" fill="#fff" opacity=".9"/><rect x="82" y="60" width="34" height="6" rx="3" fill="#fff" opacity=".6"/><rect x="82" y="73" width="40" height="6" rx="3" fill="#fff" opacity=".6"/><rect x="82" y="92" width="26" height="6" rx="3" fill="%s"/>' % GOLD
    o += '</g>'
    add('object-3d', name, doc(160, 140, o, d), 160, 140, 320)

card3d('id', 'card-id'); card3d('pan', 'card-blue'); card3d('pay', 'card-payment')

def sphere(g, col, name):
    d = ('<radialGradient id="s" cx=".32" cy=".28" r=".85"><stop offset="0" stop-color="%s"/><stop offset=".55" stop-color="%s"/><stop offset="1" stop-color="%s"/></radialGradient>' % (shade(col, 1.45), col, shade(col, .55))
         + '<filter id="bl" x="-30%" y="-30%" width="160%" height="180%"><feGaussianBlur stdDeviation="6"/></filter>')
    o = ('<ellipse cx="64" cy="122" rx="38" ry="6" fill="#000" opacity=".25" filter="url(#bl)"/><circle cx="64" cy="62" r="52" fill="url(#s)"/>'
         '<ellipse cx="46" cy="32" rx="22" ry="11" fill="#fff" opacity=".4" transform="rotate(-28 46 32)"/>'
         '<g transform="translate(33 31) scale(.97)">' + glyph(g, '#FFFFFF', '#12295C' if col == SAFFRON else '#FFD23F', shade(col, .7)) + '</g>')
    add('object-3d', name, doc(128, 128, o, d), 128, 128, 320)

for g, col in (('shield', EMERALD), ('gear', ROYAL), ('bell', SAFFRON), ('calendar', VIOLET), ('heart', ROSE)):
    sphere(g, col, 'sphere-' + g)

d = lg('a', '#2BC57B', '#0B7A4B') + '<filter id="bl" x="-30%" y="-30%" width="160%" height="180%"><feGaussianBlur stdDeviation="5"/></filter>'
o = ('<ellipse cx="84" cy="124" rx="56" ry="7" fill="#000" opacity=".22" filter="url(#bl)"/><g transform="rotate(-8 80 60)"><rect x="12" y="30" width="136" height="72" rx="10" fill="url(#a)"/>'
     '<rect x="20" y="38" width="120" height="56" rx="6" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="2"/><circle cx="80" cy="66" r="19" fill="#fff" opacity=".25"/>'
     '<g transform="translate(80 66) scale(.7)"><path d="M-8 -12h17M-8 -4h17M-8 -12h6.500a6.500 6.500 0 010 14h-6.500l13 14" stroke="#fff" stroke-width="3.500" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
     '<circle cx="34" cy="50" r="6" fill="#fff" opacity=".4"/><circle cx="126" cy="82" r="6" fill="#fff" opacity=".4"/></g>')
add('object-3d', 'note-green', doc(160, 140, o, d), 160, 140, 320)

# ---------- Illustration scenes ----------
def sparkle(x, y, s, col, op=.9):
    return '<path d="M%s %s l%s %s l%s %s l%s %s l%s %s l%s %s l%s %s z" fill="%s" opacity="%s" transform="translate(0 0)"/>' % (
        x, y - s, s * .22, s * .78, s * .78, s * .22, -s * .78, s * .22, -s * .22, s * .78, -s * .22, -s * .78, -s * .78, -s * .22, col, op) if False else \
        '<path d="M%s %s Q%s %s %s %s Q%s %s %s %s Q%s %s %s %s Q%s %s %s %s Z" fill="%s" opacity="%s"/>' % (
            x, y - s, x, y, x + s, y, x, y, x, y + s, x, y, x - s, y, x, y, x, y - s, col, op)

def scene(name, kind, cat, chips, variant, seed):
    c1, c2, dk = CATS[cat][:3]
    rnd = random.Random(seed)
    W, H = 800, 640
    pal = PALS[variant % len(PALS)]
    defs = (lg('bgb', shade(c1, 1.3) if False else c1, c2) + '<linearGradient id="soft" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="%s" stop-opacity=".22"/><stop offset="1" stop-color="%s" stop-opacity=".06"/></linearGradient>' % (c1, c2)
            + '<filter id="bl" x="-30%" y="-30%" width="160%" height="180%"><feGaussianBlur stdDeviation="12"/></filter>'
            + lg('navy', ROYAL, NAVY) + lg('okg', '#2BC57B', '#0B7A4B'))
    o = '<path d="M120 110C210 20 470 10 640 90c120 58 170 190 120 320-50 128-190 190-340 196C230 614 90 560 50 420 10 280 40 170 120 110z" fill="url(#soft)"/>'
    o += '<ellipse cx="400" cy="560" rx="270" ry="26" fill="#12295C" opacity=".14" filter="url(#bl)"/>'
    cd = 0
    def chip(g, ccat, x, y, size, rot=0):
        nonlocal cd, defs
        cd += 1
        cc1, cc2, cdk = CATS[ccat][:3]
        dd, bb = tile3d_body(g, cc1, cc2, cdk, 'z%d' % cd, accent(ccat))
        defs += dd
        return place(bb, x, y, size, rot)
    if kind == 'tile':
        g = CATS[cat][3]
        dd, bb = tile3d_body(g, c1, c2, dk, 'hero', accent(cat)); defs += dd
        o += '<ellipse cx="400" cy="320" rx="300" ry="96" fill="none" stroke="%s" stroke-width="2.500" stroke-dasharray="3 10" stroke-linecap="round" opacity=".55" transform="rotate(-14 400 320)"/>' % c2
        o += place(bb, 240, 140, 320, -4)
    elif kind == 'monitor':
        o += ('<rect x="150" y="470" width="500" height="26" rx="13" fill="#E3EAF8"/><rect x="250" y="440" width="300" height="34" rx="12" fill="#CBD5EE"/>'
              '<path d="M350 400h100l14 56H336z" fill="#B7C4E4"/>'
              '<rect x="190" y="150" width="420" height="270" rx="24" fill="#0B1A44"/><rect x="204" y="164" width="392" height="240" rx="14" fill="#fff"/>'
              '<rect x="204" y="164" width="392" height="56" rx="14" fill="url(#navy)"/><rect x="204" y="200" width="392" height="20" fill="url(#navy)"/>'
              '<rect x="224" y="182" width="90" height="10" rx="5" fill="#fff" opacity=".9"/><circle cx="572" cy="188" r="10" fill="#FFB41F"/>')
        for i in range(3):
            y = 240 + i * 46
            o += '<rect x="224" y="%d" width="352" height="34" rx="10" fill="#F1F5FD"/><rect x="236" y="%d" width="%d" height="8" rx="4" fill="#B7C4E4"/><rect x="494" y="%d" width="68" height="18" rx="9" fill="%s"/>' % (y, y + 13, 120 + i * 30, y + 8, ('#1FB56F', '#F5821F', '#4DAEFF')[i])
    elif kind == 'phone':
        o += ('<g transform="rotate(-8 400 320)"><rect x="290" y="70" width="220" height="440" rx="44" fill="#0B1A44"/><rect x="302" y="84" width="196" height="412" rx="34" fill="#fff"/>'
              '<rect x="302" y="84" width="196" height="108" rx="34" fill="url(#navy)"/><rect x="302" y="150" width="196" height="42" fill="url(#navy)"/>'
              '<rect x="326" y="114" width="80" height="12" rx="6" fill="#fff" opacity=".92"/><rect x="326" y="138" width="120" height="10" rx="5" fill="#fff" opacity=".5"/>')
        for i in range(4):
            y = 214 + i * 62
            o += '<circle cx="334" cy="%d" r="14" fill="%s"/><rect x="360" y="%d" width="100" height="9" rx="4.500" fill="#B7C4E4"/><rect x="360" y="%d" width="64" height="7" rx="3.500" fill="#E3EAF8"/>' % (y + 12, ('#1FB56F', '#1FB56F', '#F5821F', '#CBD5EE')[i], y + 2, y + 18)
        o += '</g>'
    elif kind == 'doc':
        o += ('<g transform="rotate(-6 400 320)"><rect x="250" y="80" width="300" height="400" rx="22" fill="#fff" stroke="#C9D4EC" stroke-width="2"/>'
              '<rect x="284" y="124" width="150" height="16" rx="8" fill="url(#navy)"/><rect x="284" y="162" width="232" height="10" rx="5" fill="#CBD5EE"/><rect x="284" y="186" width="232" height="10" rx="5" fill="#CBD5EE"/><rect x="284" y="210" width="170" height="10" rx="5" fill="#CBD5EE"/>'
              '<rect x="284" y="250" width="232" height="70" rx="12" fill="#F1F5FD"/><path d="M400 460l-18 56 36-18 36 18-18-56z" fill="%s"/><circle cx="400" cy="420" r="46" fill="%s"/><circle cx="400" cy="420" r="32" fill="none" stroke="#fff" stroke-width="3" opacity=".7"/>'
              '<path d="M382 421l12 12 24-28" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>') % (dk, c2)
    elif kind == 'counter':
        d1, b1 = avatar_body(seed + 5, 'cav'); defs += d1
        o += ('<g transform="translate(300 70) scale(2.2)">' + b1 + '</g>'
              '<rect x="120" y="330" width="560" height="190" rx="26" fill="url(#navy)"/><rect x="100" y="312" width="600" height="34" rx="17" fill="#FFB41F"/>'
              '<rect x="170" y="372" width="190" height="104" rx="14" fill="#fff" opacity=".12"/><rect x="400" y="372" width="230" height="16" rx="8" fill="#fff" opacity=".3"/><rect x="400" y="402" width="170" height="12" rx="6" fill="#fff" opacity=".2"/>'
              '<rect x="470" y="252" width="150" height="62" rx="12" fill="#fff"/><rect x="486" y="268" width="70" height="8" rx="4" fill="#CBD5EE"/><rect x="486" y="284" width="104" height="8" rx="4" fill="#E3EAF8"/><circle cx="596" cy="276" r="12" fill="#1FB56F"/>')
    for (g, ccat, x, y, s, rot) in chips:
        o += chip(g, ccat, x, y, s, rot)
    for i in range(7):
        x, y = rnd.randint(60, 740), rnd.randint(40, 560)
        o += sparkle(x, y, rnd.choice((8, 11, 14)), rnd.choice((pal[2], '#fff', c1)), .85)
    for i in range(4):
        o += '<circle cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-width="3" opacity=".5"/>' % (rnd.randint(60, 740), rnd.randint(40, 560), rnd.choice((7, 10, 13)), c2)
    add('illustration', name, doc(W, H, o, defs), W, H, 960)

SC = [
 ('shop-counter', 'counter', 'identity', [('id_card', 'identity', 60, 150, 110, -8), ('passport', 'travel_police', 620, 120, 120, 8), ('cert', 'certificates', 650, 330, 100, 6)], 0),
 ('track-phone', 'phone', 'bills_travel', [('check', 'labour_pf', 130, 120, 110, -8), ('clock', 'certificates', 600, 90, 100, 8), ('doc', 'printing', 90, 380, 100, 6)], 1),
 ('online-work', 'monitor', 'online_forms', [('form', 'online_forms', 90, 90, 120, -6), ('globe', 'printing', 600, 80, 110, 8), ('printer', 'printing', 620, 330, 110, -4)], 2),
 ('certificates', 'doc', 'certificates', [('cert', 'certificates', 90, 120, 110, -8), ('stamp', 'travel_police', 610, 110, 110, 8), ('shield', 'travel_police', 630, 380, 100, -6)], 3),
 ('passport', 'tile', 'travel_police', [('globe', 'printing', 70, 110, 100, -8), ('camera', 'printing', 640, 100, 100, 8), ('doc', 'identity', 620, 420, 100, -6)], 4),
 ('banking', 'tile', 'banking', [('coins', 'certificates', 70, 120, 110, -8), ('atm', 'banking', 640, 120, 110, 8), ('wallet', 'banking', 100, 420, 100, 6)], 5),
 ('farmer', 'tile', 'farmer', [('umbrella', 'bills_travel', 70, 100, 110, -8), ('id_card', 'identity', 640, 120, 100, 8), ('map', 'land_revenue', 630, 400, 100, -6)], 1),
 ('pension', 'tile', 'pension', [('heart', 'pension', 70, 110, 110, -8), ('clock', 'certificates', 650, 110, 100, 8), ('check', 'labour_pf', 120, 420, 100, 6)], 3),
 ('labour', 'tile', 'labour_pf', [('briefcase', 'online_forms', 70, 120, 110, -8), ('users', 'identity', 640, 120, 100, 8), ('wallet', 'banking', 640, 400, 100, -6)], 1),
 ('printing', 'monitor', 'printing', [('printer', 'printing', 90, 110, 120, -6), ('copy', 'printing', 610, 90, 110, 8), ('camera', 'printing', 640, 340, 100, -6)], 0),
 ('railway', 'tile', 'bills_travel', [('ticket', 'certificates', 70, 120, 110, -8), ('clock', 'certificates', 640, 110, 100, 8), ('phone', 'bills_travel', 640, 400, 100, -6)], 4),
 ('security', 'tile', 'travel_police', [('lock', 'identity', 70, 120, 100, -8), ('check', 'labour_pf', 650, 110, 100, 8), ('police', 'travel_police', 100, 420, 100, 6)], 2),
 ('support', 'counter', 'certificates', [('chat', 'online_forms', 80, 140, 110, -8), ('phone', 'bills_travel', 630, 100, 100, 8), ('mail', 'banking', 650, 330, 100, 6)], 3),
 ('land-records', 'doc', 'land_revenue', [('map', 'land_revenue', 80, 110, 110, -8), ('house', 'land_revenue', 620, 110, 110, 8), ('receipt', 'certificates', 640, 380, 100, -6)], 5),
 ('digital-id', 'phone', 'identity', [('id_card', 'identity', 100, 110, 110, -8), ('shield', 'travel_police', 620, 100, 100, 8), ('user', 'identity', 90, 400, 100, 6)], 0),
 ('not-found', 'tile', 'other', [('search', 'printing', 80, 110, 110, -8), ('doc', 'printing', 640, 110, 100, 8), ('clock', 'certificates', 120, 420, 90, 6)], 2),
]
for i, (nm, kind, cat, chips, var) in enumerate(SC):
    scene('scene-' + nm, kind, cat, chips, var, 500 + i * 13)

# ---------- Badges and UI ----------
STATUS = [('submitted', 'doc', '#4D6FD6'), ('under-review', 'search', '#2347B5'), ('documents-required', 'form', '#F5821F'), ('processing', 'gear', '#0E9AA7'),
          ('completed', 'check', '#1FB56F'), ('rejected', 'shield', '#E5484D'), ('cancelled', 'bell', '#7A879E')]
def badge(g, col, name, group):
    d = lg('a', shade(col, 1.2), shade(col, .78))
    b = '<circle cx="48" cy="48" r="46" fill="url(#a)"/><path d="M10 34C16 14 34 4 54 4c-22 8-34 18-44 30z" fill="#fff" opacity=".22"/><g transform="translate(22 22) scale(.64)">' + glyph(g, '#FFFFFF', '#12295C' if col == '#F5821F' else '#FFD23F', shade(col, .8)) + '</g>'
    add(group, name, doc(96, 96, b, d), 96, 96)
for nm, g, col in STATUS: badge(g, col, nm, 'badge-status')
for nm, g, col in (('cash', 'coins', '#1FB56F'), ('upi', 'phone', '#6A4CD8'), ('card', 'atm', '#2347B5'), ('other', 'wallet', '#F5821F')): badge(g, col, nm, 'badge-payment')
for nm, g, col in (('secure', 'lock', '#12295C'), ('private', 'shield', '#0E8A5B'), ('bilingual', 'globe', '#2347B5'), ('fast', 'clock', '#F5821F'), ('no-register', 'user', '#6A4CD8'), ('local', 'pin', '#E5484D')): badge(g, col, nm, 'badge-trust')
for nm, g, col in (('whatsapp', 'chat', '#1FB56F'), ('call', 'phone', '#0E8A5B'), ('email', 'mail', '#2347B5'), ('location', 'pin', '#E5484D')): badge(g, col, nm, 'badge-contact')
for n_ in (1, 2, 3):
    d = lg('a', '#FFD36B', '#F5821F')
    b = '<circle cx="48" cy="48" r="44" fill="url(#a)"/><ellipse cx="36" cy="26" rx="22" ry="10" fill="#fff" opacity=".35" transform="rotate(-26 36 26)"/><text x="48" y="66" text-anchor="middle" font-family="Baloo 2,Hind,Arial,sans-serif" font-weight="800" font-size="54" fill="#12295C">%d</text>' % n_
    add('badge-step', 'step-%d' % n_, doc(96, 96, b, d), 96, 96)
for nm, g, col in (('empty-search', 'search', '#7A879E'), ('error', 'bell', '#E5484D'), ('success', 'check', '#1FB56F')): badge(g, col, nm, 'badge-state')

# ---------- Logos ----------
def logo_mark(size=128, bg=True):
    d = lg('a', '#2F5BD8', NAVY)
    b = ('<rect width="128" height="128" rx="32" fill="url(#a)"/>' if bg else '') + '<path d="M40 94V34h26a17 17 0 010 34H52" fill="none" stroke="#fff" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/><circle cx="92" cy="92" r="10" fill="#FFB41F"/>'
    return d, b
d, b = logo_mark(); add('logo', 'mark', doc(128, 128, b, d), 128, 128, 512); add('logo', 'mark-192', doc(128, 128, b, d), 128, 128, 192)
d, b = logo_mark(); add('logo', 'mark-maskable', doc(128, 128, '<rect width="128" height="128" fill="#12295C"/><g transform="translate(19 19) scale(.7)">' + b.replace('<rect width="128" height="128" rx="32" fill="url(#a)"/>', '') + '</g>', d), 128, 128, 512)
d, b = logo_mark(bg=False); add('logo', 'mark-white', doc(128, 128, b.replace('#FFB41F', '#FFB41F'), ''), 128, 128, 256)
d, b = logo_mark()
add('logo', 'horizontal', doc(520, 128, '<g>' + b + '</g><text x="150" y="62" font-family="Baloo 2,Hind,Arial,sans-serif" font-weight="800" font-size="46" fill="#12295C">Pappu Communication</text><text x="152" y="100" font-family="Hind,Arial,sans-serif" font-weight="600" font-size="26" fill="#4A5A7D">Gadwa Chowk</text>', d), 520, 128, 1040)
og_d = lg('og', NAVY, ROYAL)
og = ('<rect width="1200" height="630" fill="url(#og)"/><circle cx="1010" cy="120" r="260" fill="#FFB41F" opacity=".2"/><circle cx="1100" cy="560" r="200" fill="#2BC57B" opacity=".2"/>'
      '<g transform="translate(70 70) scale(.9)">' + logo_mark()[1] + '</g>'
      '<text x="70" y="330" font-family="Baloo 2,Hind,Arial,sans-serif" font-weight="800" font-size="88" fill="#fff">Pappu Communication</text>'
      '<text x="74" y="400" font-family="Hind,Arial,sans-serif" font-weight="600" font-size="38" fill="#FFD36B">Gadwa Chowk  |  6201742826</text>'
      '<text x="74" y="460" font-family="Hind,Arial,sans-serif" font-size="30" fill="#CFE0FF">PAN card, passport, certificates, pension, printing and more</text>')
og_defs = og_d + logo_mark()[0].replace('id="a"', 'id="a"')
add('logo', 'og-image', doc(1200, 630, og, og_defs), 1200, 630, 1200)

# ---------- Write ----------
def write_all(render_png=True):
    if os.path.isdir(OUT): shutil.rmtree(OUT)
    for a in assets:
        p = os.path.join(OUT, 'svg', a['group']); os.makedirs(p, exist_ok=True)
        open(os.path.join(p, a['name'] + '.svg'), 'w', encoding='utf-8').write(a['svg'])
    if render_png:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            br = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
            pg = br.new_page(viewport={'width': 1300, 'height': 900})
            for a in assets:
                pw_, ph_ = a['pw'], int(round(a['pw'] * a['h'] / a['w']))
                b64 = base64.b64encode(a['svg'].encode('utf-8')).decode()
                pg.set_viewport_size({'width': pw_, 'height': ph_})
                pg.set_content('<html><body style="margin:0;background:transparent"><img id="i" src="data:image/svg+xml;base64,%s" width="%d" height="%d" style="display:block"></body></html>' % (b64, pw_, ph_))
                pg.wait_for_function('document.getElementById("i").complete')
                p = os.path.join(OUT, 'png', a['group']); os.makedirs(p, exist_ok=True)
                if a['group'] == 'background':  # opaque, so JPEG is far smaller than PNG
                    pg.screenshot(path=os.path.join(p, a['name'] + '.jpg'), type='jpeg', quality=80, clip={'x': 0, 'y': 0, 'width': pw_, 'height': ph_})
                else:
                    pg.screenshot(path=os.path.join(p, a['name'] + '.png'), omit_background=True, clip={'x': 0, 'y': 0, 'width': pw_, 'height': ph_})
            br.close()
    man = {}
    for a in assets: man.setdefault(a['group'], []).append(a['name'])
    json.dump(man, open(os.path.join(OUT, 'manifest.json'), 'w'), indent=1)
    return man

if __name__ == '__main__':
    man = write_all(render_png='--svg-only' not in sys.argv)
    total = sum(len(v) for v in man.values())
    print('SVG designs:', total)
    for g, v in man.items(): print('  %-22s %d' % (g, len(v)))
