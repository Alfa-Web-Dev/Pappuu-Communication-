"""Glyph library: 54 simple glyphs drawn in a 64x64 box.
Tokens: @P primary fill, @A accent fill, @D cut-out/detail colour."""
import math

def _gear():
    teeth = ''.join('<rect x="28" y="6" width="8" height="12" rx="2" fill="@P" transform="rotate(%d 32 32)"/>' % a for a in range(0, 360, 45))
    return teeth + '<circle cx="32" cy="32" r="15" fill="@P"/><circle cx="32" cy="32" r="6.5" fill="@D"/><circle cx="32" cy="32" r="2.5" fill="@A"/>'

def _coins():
    out = ''
    for y in (44, 34, 24):
        out += '<path d="M14 %d v5 c0 3.5 8 6 18 6 s18-2.5 18-6 v-5z" fill="@A"/><ellipse cx="32" cy="%d" rx="18" ry="6.5" fill="@P"/>' % (y, y)
    return out

def _wheat():
    out = '<path d="M32 58V20" stroke="@P" stroke-width="4" stroke-linecap="round"/>'
    for i, y in enumerate((16, 25, 34, 43)):
        col = '@A' if i == 0 else '@P'
        out += '<ellipse cx="24.5" cy="%d" rx="4" ry="7" transform="rotate(-32 24.5 %d)" fill="%s"/>' % (y, y, col)
        out += '<ellipse cx="39.5" cy="%d" rx="4" ry="7" transform="rotate(32 39.5 %d)" fill="%s"/>' % (y, y, col)
    out += '<ellipse cx="32" cy="10" rx="4" ry="7" fill="@A"/>'
    return out

def _calendar():
    dots = ''.join('<rect x="%d" y="%d" width="6" height="6" rx="1.5" fill="@D"/>' % (16 + i * 11, 33 + j * 10) for j in range(2) for i in range(4))
    return '<rect x="8" y="12" width="48" height="44" rx="6" fill="@P"/><path d="M8 18a6 6 0 016-6h36a6 6 0 016 6v8H8z" fill="@A"/><rect x="18" y="6" width="5" height="12" rx="2.5" fill="@P"/><rect x="41" y="6" width="5" height="12" rx="2.5" fill="@P"/>' + dots

GLYPHS = {
 'id_card': '<rect x="7" y="15" width="50" height="34" rx="6" fill="@P"/><circle cx="22" cy="28" r="5.5" fill="@D"/><path d="M12 43c1-6 5-8 10-8s9 2 10 8z" fill="@D"/><rect x="37" y="24" width="14" height="3.5" rx="1.7" fill="@A"/><rect x="37" y="31" width="10" height="3.5" rx="1.7" fill="@A"/><rect x="37" y="38" width="12" height="3.5" rx="1.7" fill="@A"/>',
 'passport': '<rect x="14" y="8" width="36" height="48" rx="5" fill="@P"/><circle cx="32" cy="28" r="9" fill="none" stroke="@D" stroke-width="2.6"/><path d="M23 28h18M32 19c-4 5-4 13 0 18M32 19c4 5 4 13 0 18" fill="none" stroke="@D" stroke-width="2"/><rect x="22" y="44" width="20" height="3.5" rx="1.7" fill="@A"/>',
 'cert': '<rect x="8" y="10" width="48" height="36" rx="5" fill="@P"/><rect x="15" y="17" width="24" height="3.5" rx="1.7" fill="@D"/><rect x="15" y="25" width="16" height="3.5" rx="1.7" fill="@A"/><path d="M38 40l-4 16 9-5 9 5-4-16z" fill="@A"/><circle cx="43" cy="37" r="9" fill="@A"/><circle cx="43" cy="37" r="4" fill="@P"/>',
 'shield': '<path d="M32 7l19 7v14c0 13-8 21-19 28C21 49 13 41 13 28V14z" fill="@P"/><path d="M22 31l8 8 13-15" fill="none" stroke="@D" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>',
 'police': '<path d="M32 7l19 7v14c0 13-8 21-19 28C21 49 13 41 13 28V14z" fill="@P"/><polygon points="32,19 35.5,27 44,27.8 37.5,33.4 39.5,41.8 32,37.3 24.5,41.8 26.5,33.4 20,27.8 28.5,27" fill="@A"/>',
 'wheel': '<circle cx="32" cy="32" r="22" fill="none" stroke="@P" stroke-width="5.5"/><path d="M32 38v17M27 29.5L12 26M37 29.5L52 26" stroke="@P" stroke-width="5" stroke-linecap="round"/><circle cx="32" cy="32" r="6" fill="@A"/>',
 'doc': '<path d="M16 7h22l13 13v33a4 4 0 01-4 4H16a4 4 0 01-4-4V11a4 4 0 014-4z" fill="@P"/><path d="M38 7v13h13z" fill="@A"/><rect x="19" y="29" width="26" height="3.5" rx="1.7" fill="@D"/><rect x="19" y="37" width="26" height="3.5" rx="1.7" fill="@D"/><rect x="19" y="45" width="16" height="3.5" rx="1.7" fill="@A"/>',
 'printer': '<rect x="18" y="7" width="28" height="15" rx="3" fill="@A"/><rect x="7" y="20" width="50" height="25" rx="6" fill="@P"/><rect x="17" y="36" width="30" height="21" rx="3" fill="@P" stroke="@D" stroke-width="2.5"/><rect x="22" y="43" width="20" height="3" rx="1.5" fill="@D"/><rect x="22" y="49" width="14" height="3" rx="1.5" fill="@A"/><circle cx="49" cy="27" r="2.6" fill="@D"/>',
 'camera': '<path d="M22 13h20l3 6h8a4 4 0 014 4v26a4 4 0 01-4 4H11a4 4 0 01-4-4V23a4 4 0 014-4h8z" fill="@P"/><circle cx="32" cy="35" r="12" fill="@D"/><circle cx="32" cy="35" r="7" fill="@A"/><circle cx="49" cy="26" r="2.2" fill="@A"/>',
 'coins': _coins(),
 'bank': '<path d="M32 7L7 22h50z" fill="@P"/><rect x="12" y="26" width="7" height="22" rx="1" fill="@P"/><rect x="23" y="26" width="7" height="22" rx="1" fill="@P"/><rect x="34" y="26" width="7" height="22" rx="1" fill="@P"/><rect x="45" y="26" width="7" height="22" rx="1" fill="@P"/><rect x="7" y="50" width="50" height="7" rx="2.5" fill="@A"/><circle cx="32" cy="16" r="3.2" fill="@D"/>',
 'wallet': '<rect x="8" y="13" width="44" height="14" rx="5" fill="@A"/><rect x="7" y="20" width="50" height="34" rx="7" fill="@P"/><rect x="38" y="31" width="21" height="13" rx="6.5" fill="@A"/><circle cx="45.5" cy="37.5" r="2.6" fill="@D"/>',
 'transfer': '<path d="M10 22h38" stroke="@P" stroke-width="5.5" stroke-linecap="round"/><path d="M39 12l11 10-11 10" fill="none" stroke="@P" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M54 42H16" stroke="@A" stroke-width="5.5" stroke-linecap="round"/><path d="M25 32L14 42l11 10" fill="none" stroke="@A" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>',
 'train': '<rect x="13" y="7" width="38" height="42" rx="9" fill="@P"/><rect x="19" y="13" width="26" height="15" rx="3.5" fill="@D"/><circle cx="23" cy="39" r="3.2" fill="@A"/><circle cx="41" cy="39" r="3.2" fill="@A"/><path d="M20 49l-6 9M44 49l6 9" stroke="@P" stroke-width="4.5" stroke-linecap="round"/><rect x="26" y="9.5" width="12" height="2.5" rx="1.2" fill="@A"/>',
 'bolt': '<circle cx="32" cy="32" r="24" fill="@A" opacity=".45"/><path d="M37 5L14 36h14l-4 23 26-35H35z" fill="@P"/>',
 'phone': '<rect x="17" y="5" width="30" height="54" rx="8" fill="@P"/><rect x="22" y="13" width="20" height="31" rx="2.5" fill="@D"/><circle cx="32" cy="51" r="2.6" fill="@A"/><path d="M27 29h10M27 36h6" stroke="@A" stroke-width="3" stroke-linecap="round"/>',
 'wheat': _wheat(),
 'house': '<path d="M32 7L5 30h9v25h36V30h9z" fill="@P"/><rect x="26" y="38" width="12" height="17" rx="2.5" fill="@D"/><circle cx="32" cy="27" r="4.2" fill="@A"/>',
 'map': '<path d="M7 15l16-7 18 7 16-7v42l-16 7-18-7-16 7z" fill="@P"/><path d="M23 8v42M41 15v42" stroke="@D" stroke-width="2.2"/><circle cx="32" cy="29" r="7.5" fill="@A"/><circle cx="32" cy="29" r="3" fill="@D"/>',
 'elder': '<circle cx="28" cy="15" r="7.5" fill="@P"/><path d="M15 55V35c0-8 5-12 13-12s12 4 12 12v20z" fill="@P"/><path d="M48 57V32a5 5 0 00-10 0" fill="none" stroke="@A" stroke-width="4.5" stroke-linecap="round"/>',
 'helmet': '<path d="M9 58c0-12 9-19 23-19s23 7 23 19z" fill="@P"/><circle cx="32" cy="31" r="11" fill="@P"/><path d="M16 30a16 16 0 0132 0z" fill="@A"/><rect x="11" y="28" width="42" height="6" rx="3" fill="@A"/><rect x="28.500" y="9" width="7" height="14" rx="3.500" fill="@A"/>',
 'briefcase': '<path d="M21 21v-5a4 4 0 014-4h14a4 4 0 014 4v5" fill="none" stroke="@P" stroke-width="4.5"/><rect x="7" y="20" width="50" height="35" rx="6" fill="@P"/><rect x="7" y="33" width="50" height="4.5" fill="@A"/><rect x="28" y="30" width="8" height="11" rx="2" fill="@D"/>',
 'users': '<circle cx="24" cy="21" r="8.5" fill="@P"/><path d="M7 54c0-11 7-18 17-18s17 7 17 18z" fill="@P"/><circle cx="45" cy="24" r="6.5" fill="@A"/><path d="M36 40c3-2.6 6.4-4 10-4 8 0 13 6 13 18H44z" fill="@A"/>',
 'user': '<circle cx="32" cy="20" r="11" fill="@P"/><path d="M10 56c0-13 9-21 22-21s22 8 22 21z" fill="@P"/><circle cx="48" cy="46" r="6" fill="@A"/>',
 'check': '<circle cx="32" cy="32" r="24" fill="@P"/><path d="M20 33l9 9 16-19" stroke="@D" stroke-width="5.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
 'clock': '<circle cx="32" cy="32" r="24" fill="@P"/><path d="M32 17v16l10 6" stroke="@D" stroke-width="4.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="32" cy="33" r="3" fill="@A"/>',
 'pin': '<path d="M32 5c-11.500 0-20 8.500-20 19 0 14 20 35 20 35s20-21 20-35C52 13.500 43.500 5 32 5z" fill="@P"/><circle cx="32" cy="24" r="9" fill="@D"/><circle cx="32" cy="24" r="4" fill="@A"/>',
 'mail': '<rect x="6" y="13" width="52" height="38" rx="6" fill="@P"/><path d="M10 18l22 18 22-18" fill="none" stroke="@D" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><circle cx="51" cy="15" r="7" fill="@A"/>',
 'chat': '<path d="M12 9h40a6 6 0 016 6v23a6 6 0 01-6 6H32l-12 11V44h-8a6 6 0 01-6-6V15a6 6 0 016-6z" fill="@P"/><circle cx="21" cy="26.500" r="3.200" fill="@D"/><circle cx="32" cy="26.500" r="3.200" fill="@A"/><circle cx="43" cy="26.500" r="3.200" fill="@D"/>',
 'search': '<circle cx="27" cy="27" r="17" fill="none" stroke="@P" stroke-width="6.5"/><path d="M40 40l17 17" stroke="@A" stroke-width="7.5" stroke-linecap="round"/>',
 'gear': _gear(),
 'star': '<polygon points="32,5 39.500,23.500 59,25 44,37.500 49,57 32,46.500 15,57 20,37.500 5,25 24.500,23.500" fill="@P"/><circle cx="32" cy="33" r="5.500" fill="@A"/>',
 'lock': '<path d="M20 28v-7a12 12 0 0124 0v7" fill="none" stroke="@P" stroke-width="6"/><rect x="11" y="28" width="42" height="29" rx="6.500" fill="@P"/><circle cx="32" cy="40" r="4.500" fill="@A"/><rect x="30" y="42" width="4" height="9" rx="2" fill="@A"/>',
 'atm': '<rect x="6" y="14" width="52" height="34" rx="6.500" fill="@P"/><rect x="6" y="22" width="52" height="8" fill="@D"/><rect x="13" y="37" width="15" height="4.500" rx="2.200" fill="@A"/><circle cx="47" cy="40" r="5.500" fill="@A"/><circle cx="40.500" cy="40" r="5.500" fill="@A" opacity=".65"/><path d="M32 50v8m-5-4l5 5 5-5" stroke="@A" stroke-width="3.500" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
 'form': '<rect x="11" y="9" width="42" height="48" rx="6" fill="@P"/><rect x="22" y="5" width="20" height="11" rx="4" fill="@A"/><path d="M19 29l4 4 7-8" stroke="@D" stroke-width="3.500" fill="none" stroke-linecap="round" stroke-linejoin="round"/><rect x="35" y="28" width="11" height="3.500" rx="1.700" fill="@D"/><path d="M19 43l4 4 7-8" stroke="@D" stroke-width="3.500" fill="none" stroke-linecap="round" stroke-linejoin="round"/><rect x="35" y="42" width="11" height="3.500" rx="1.700" fill="@D"/>',
 'scales': '<path d="M32 12v40M17 54h30" stroke="@P" stroke-width="5" stroke-linecap="round"/><path d="M11 21h42" stroke="@P" stroke-width="4" stroke-linecap="round"/><path d="M11 21L4 38a7.500 7.500 0 0015 0z" fill="@A"/><path d="M53 21l-7 17a7.500 7.500 0 0015 0z" fill="@A"/><circle cx="32" cy="11" r="4.500" fill="@P"/>',
 'stamp': '<circle cx="32" cy="14" r="8" fill="@A"/><rect x="27.500" y="18" width="9" height="16" rx="3" fill="@P"/><rect x="12" y="34" width="40" height="11" rx="4.500" fill="@P"/><rect x="8" y="49" width="48" height="7" rx="3.500" fill="@A"/>',
 'globe': '<circle cx="32" cy="32" r="24" fill="@P"/><path d="M8 32h48M32 8c-10 8-10 40 0 48M32 8c10 8 10 40 0 48" stroke="@D" stroke-width="3" fill="none"/><circle cx="46" cy="18" r="5" fill="@A"/>',
 'heart': '<path d="M32 56C13 43 7 32 7 23a14 14 0 0125-7 14 14 0 0125 7c0 9-6 20-25 33z" fill="@P"/><path d="M14 31h11l4-9 6 16 4-7h11" stroke="@A" stroke-width="3.500" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
 'wheelchair': '<circle cx="25" cy="11" r="5.500" fill="@P"/><path d="M25 20v19h17l8 15M25 29h15" stroke="@P" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M19 37a15 15 0 1019 19" stroke="@A" stroke-width="5" fill="none" stroke-linecap="round"/>',
 'umbrella': '<path d="M5 33a27 27 0 0154 0z" fill="@P"/><path d="M32 33v18a5.500 5.500 0 01-11 0" stroke="@A" stroke-width="4.500" fill="none" stroke-linecap="round"/><path d="M32 5v4" stroke="@P" stroke-width="4" stroke-linecap="round"/><path d="M19 33c0-9 3-18 6-24M45 33c0-9-3-18-6-24" stroke="@D" stroke-width="2.500" fill="none"/>',
 'truck': '<rect x="3" y="15" width="34" height="28" rx="4" fill="@P"/><path d="M37 23h12l11 11v9H37z" fill="@A"/><rect x="43" y="27" width="8" height="6" rx="1" fill="@D"/><circle cx="17" cy="46" r="6.500" fill="@P" stroke="@D" stroke-width="3"/><circle cx="47" cy="46" r="6.500" fill="@A" stroke="@D" stroke-width="3"/>',
 'pencil': '<path d="M9 55l4-14L41 13a6.500 6.500 0 019 9L22 50z" fill="@P"/><path d="M9 55l13-5-8-8z" fill="@A"/><path d="M35 19l10 10" stroke="@D" stroke-width="3"/>',
 'copy': '<rect x="7" y="7" width="31" height="39" rx="5" fill="@A"/><rect x="21" y="17" width="31" height="40" rx="5" fill="@P"/><rect x="27" y="27" width="19" height="3.500" rx="1.700" fill="@D"/><rect x="27" y="35" width="19" height="3.500" rx="1.700" fill="@D"/><rect x="27" y="43" width="11" height="3.500" rx="1.700" fill="@A"/>',
 'calendar': _calendar(),
 'bell': '<path d="M32 7c-9 0-15 7-15 16v11l-5 8h40l-5-8V23c0-9-6-16-15-16z" fill="@P"/><path d="M26 49a6 6 0 0012 0z" fill="@A"/><circle cx="32" cy="6" r="3" fill="@A"/>',
 'receipt': '<path d="M13 5h38v54l-6.300-4-6.300 4-6.300-4-6.300 4-6.300-4-6.500 4z" fill="@P"/><rect x="20" y="15" width="24" height="3.500" rx="1.700" fill="@D"/><rect x="20" y="23" width="24" height="3.500" rx="1.700" fill="@D"/><rect x="20" y="31" width="14" height="3.500" rx="1.700" fill="@D"/><rect x="20" y="40" width="24" height="6" rx="3" fill="@A"/>',
 'ticket': '<path d="M5 17h54v11a5 5 0 000 10v11H5V38a5 5 0 000-10z" fill="@P"/><path d="M42 20v26" stroke="@D" stroke-width="3" stroke-dasharray="4 4"/><polygon points="23,24 26,31 33,31.500 27.500,36 29.500,43 23,39 16.500,43 18.500,36 13,31.500 20,31" fill="@A"/>',
 'folder': '<path d="M5 16a4 4 0 014-4h16l6 7h24a4 4 0 014 4v29a4 4 0 01-4 4H9a4 4 0 01-4-4z" fill="@P"/><path d="M5 28a4 4 0 014-4h46a4 4 0 014 4v24a4 4 0 01-4 4H9a4 4 0 01-4-4z" fill="@A"/>',
 'ballot': '<rect x="19" y="6" width="26" height="32" rx="3" fill="@A" transform="rotate(-6 32 22)"/><path d="M25 21l5 5 8-10" stroke="@D" stroke-width="3.500" fill="none" stroke-linecap="round" stroke-linejoin="round" transform="rotate(-6 32 22)"/><rect x="7" y="30" width="50" height="27" rx="5.500" fill="@P"/><rect x="22" y="37" width="20" height="4.500" rx="2.200" fill="@D"/>',
 'basket': '<path d="M20 26l8-15M44 26L36 11" stroke="@A" stroke-width="4.500" stroke-linecap="round"/><path d="M9 28h46l-5 27H14z" fill="@P"/><rect x="5" y="23" width="54" height="7" rx="3.500" fill="@A"/><path d="M24 36v12M32 36v12M40 36v12" stroke="@D" stroke-width="3" stroke-linecap="round"/>',
 'grid': '<rect x="7" y="7" width="22" height="22" rx="6" fill="@P"/><rect x="35" y="7" width="22" height="22" rx="6" fill="@A"/><rect x="7" y="35" width="22" height="22" rx="6" fill="@A"/><rect x="35" y="35" width="22" height="22" rx="6" fill="@P"/>',
 'edit': '<rect x="9" y="8" width="38" height="48" rx="6" fill="@P"/><rect x="16" y="17" width="22" height="3.500" rx="1.700" fill="@D"/><rect x="16" y="25" width="22" height="3.500" rx="1.700" fill="@D"/><path d="M28 48l3-11 19-19a5.500 5.500 0 018 8L39 45z" fill="@A"/><path d="M28 48l11-3-8-8z" fill="@P"/>',
}

def glyph(name, P, A, D):
    return GLYPHS[name].replace('@P', P).replace('@A', A).replace('@D', D)
