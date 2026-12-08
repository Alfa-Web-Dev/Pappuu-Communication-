# Pappu Communication: Design System (Stage 2)

## Brief in one line

A mobile-first, Hindi-first service counter on the web: a customer finds a service, sees what to bring, applies, and tracks the application with a token. The owner runs the shop from the same visual system.

Audience: walk-in and nearby customers in Gadwa area, mostly on phones, many reading Hindi first. Primary job: find the right service in under ten seconds. The poster's brief colours are fixed by the owner: navy, white, green, saffron.

## Plan

### Colour (named, light theme)

| Name | Hex | Role |
|---|---|---|
| Counter Navy | #12295C | Text on light, primary buttons, header |
| Slip White | #FFFFFF | Surfaces |
| Paper Blue | #F3F6FC | Page background |
| Field Green | #1B7F45 | Success, completed, call-to-action secondary |
| Saffron | #F59E1B | Accent fill only (never text on white) |
| Signal Red | #C4302B | Errors and rejected only |

Dark theme keeps the same hues with lifted values (see `web/css/tokens.css`). Saffron is always a fill with navy text on it, because saffron text on white fails contrast.

### Type

- Display: Baloo 2. A friendly, sign-painter weight that echoes the bold lettering on the shop's poster, in both Devanagari and Latin.
- Body and UI: Hind. Very clear at small sizes in Devanagari and Latin, so forms and tables stay readable on cheap phones.
- Scale: 14 / 16 / 18 / 22 / 28 / 40 / 56. Hindi runs about 10% looser in line-height than English. Body line length stays under 65 characters.
- Sentence case everywhere. Devanagari has no capitals, so no all-caps labels in either language.

### Layout concept

Left aligned, single strong column on mobile, a 12-column grid from tablet up. The first screen is the job itself: one big search box and the tracking slip, not a slogan.

```
Mobile                         Desktop
+------------------+           +--------------------------------------+
| logo       hi/en |           | logo   Services  Track  Contact  hi |
| ---------------- |           |                                      |
| Find a service   |           | Find a service        +-----------+  |
| [ search      ]  |           | [ search          ]   | TRACK     |  |
| chips (scroll)   |           | chips                 | slip with |  |
| [Track slip]     |           |                       | status    |  |
| tile             |           | tile  tile  tile  tile+-----------+  |
| tile             |           | tile  tile  tile  tile               |
| ...              |           +--------------------------------------+
+------------------+
```

### The memorable thing

The tracking token. The application tracker is drawn as a physical counter slip: a notched ticket edge, a stamped status, and the application ID in large type. It is the one place that gets a distinctive shape. The same slip is used for the printable receipt, so the website, the dashboard and the paper in the customer's hand look like one system.

### Principles

1. The poster's wall of coloured tiles is the brand. We keep colour-coding by category, but make each tile calm: white surface, a coloured spine, one clear name, no shadows.
2. Structure carries meaning. Spines show category, the slip shows status, numbered steps appear only for the real three-step process.
3. Status is never colour alone: every status has an icon and a word.
4. One motion moment: the status stamp lands on the slip when tracking returns a result. Everything else is still, and all motion is switched off for people who prefer reduced motion.
5. Honest empty fields: if a fee has not been verified, the tile says "Ask at the counter" instead of showing a number.

## Review of the plan against generic defaults

| First idea | Why it was a default | Change made |
|---|---|---|
| Hero with large number and three stat chips | Default SaaS hero, and we have no real numbers to show | Hero is a working search box plus the tracking slip |
| Same rounded card with soft shadow for everything | Template kit | Tiles use a spine and no shadow; only the slip has a distinct notched shape; radii differ by role (tiles 8, controls 10, slip 14) |
| Small tracked caps label above every heading | Template chrome | Removed. Headings stand alone |
| Single word of headline in saffron | Common generated tell | Headline is plain navy |
| Noto Sans Devanagari for everything | Default Hindi choice | Baloo 2 for display, Hind for UI |
| Numbered 01 02 03 on features | Content is not a sequence | Numbers kept only on "How it works", which is a real sequence |

## Accessibility floor

Keyboard focus ring on every control, minimum 44px touch targets, text contrast at least 4.5 to 1 against its background in both themes, language set on the page (`lang="hi"` or `lang="en"`), no information carried by colour alone, reduced-motion respected.

## Files

- `web/css/tokens.css`: colours, type, spacing, radii, themes, status tokens.
- `design/preview.html`: static preview of the system with Hindi/English and light/dark switches. It uses clearly labelled sample content, not production data.

## Checks run on the preview

Run in headless Chrome at 390px (phone) and 1280px (desktop), light and dark, Hindi and English: no horizontal scroll on phone, no console errors, live search filters tiles, empty state appears for no match, tracking form shows the stamped sample result.

Not yet checked: the Baloo 2 and Hind fonts (they load from Google Fonts and this workspace has no network, so the screenshots used fallback fonts), real-device testing, and a screen-reader pass. These are on the Stage 3 checklist.

---

# Design v2 (multi-page site and asset library)

## Research that informed the palette

- UAE Design System, "The Color Psychology of Government Trust": blue is the default for trust but is not universal; keep colour meanings consistent, never rely on colour alone, 4.5:1 contrast for text.
- GOV.UK Design System colour guidance: WCAG 2.2 AA contrast, functional colours used only for their purpose (error, success, focus).
- Isometric and 3D icon style references (Icons8, IBM illustration guidance) for the depth, highlight and soft-shadow treatment.
- CSC branding guidelines page could not be read in full, so no CSC or Digital India marks are used anywhere.

## Palette v2

| Name | Hex | Use |
|---|---|---|
| Navy | #12295C | Text, primary buttons, footer |
| Royal | #2347B5 | Gradients, links, hover |
| Marigold | #FFB41F | Accent fill and call-to-action (never text on white) |
| Emerald | #0E8A5B | Success, call and WhatsApp actions |
| Mist | #F5F8FE | Page background |
| Category hues | teal, violet, rose, coral, lime, terracotta, sky | One per service category |

Dark theme keeps the same hues with lifted values.

## Asset library

Generated from code by `tools/build_assets.py` (490 original designs, no stock art): service and category icons in flat and 3D, 53 glyphs in 3 colourways, 98 glyph avatars, 30 backgrounds, 24 3D objects, 16 illustrations, status/payment/trust/contact badges and logos. Browse at `web/assets/library.html`. Rebuild with `python3 tools/build_assets.py`.

There are no photographs. Real photos of the shop, or of the manager with his consent, can be dropped into `web/assets/photos/` later.

## Pages

Static, bilingual pages generated by `tools/build_site.py`: home, services, one page per confirmed service (32), apply, track, about, FAQ, contact, privacy and 404. No testimonials are shown because none exist yet; invented reviews are not acceptable.

---

# Design v3 (current): premium white theme

- One light theme only; dark mode removed. Poppins (Latin and Devanagari), huge bold centred headline, avatar pill with the manager's photo, large rounded staggered colour cards with 3D illustrations, soft grey service cards, navy footer card.
- Card tones (white text, all >= 4.5:1): #3a5fc9, #0f7a6c, #b2492f, #6a4cc0, #b8326a, #2f7a3e.
- Logo built from the owner's supplied portrait (`tools/build_logo.py` -> `web/brand/`): round photo, navy ring, gold "P" badge, favicon, PWA icons, OG image.
- Removed: Apply and Track pages and all status assets from the site. Contact is one simple form (`apps-script/Code.gs`, see `docs/APPS_SCRIPT_SETUP.md`), with WhatsApp and call fallback.
- Location: Google Maps link supplied by the owner is used as an "Open in Google Maps" button. The short link could not be read here (fetch service rate limit), so no street address or embedded map is shown yet.

## Design v4 (Dec 7, later)
Black header and footer (language switch moved to the footer; header shows the full "Pappu Communication" name and a gold call button). Pages use light pastel fills (--p1..p6, dark ink text, contrast checked) with layered soft shadows tinted by card colour. Kalam (supports Devanagari) is the handwritten accent for the hero line, owner signature and footer tagline; Poppins stays the body font. Motion: popular services in a scroll-snap carousel (arrows, keyboard, gentle autoplay that pauses on hover/touch/focus), scroll-reveal on sections, floating 3D objects with slight parallax in the hero, sticky header shadow. All motion is off when the visitor prefers reduced motion.
Research note: web searches on 2026 design trends and script-font pairing returned only result listings (no page was read in full), so the choices rest on established practice (reduced-motion support, AA contrast, scroll-snap carousels), not on a detailed source review.

## Design v5 (compact professional layout)
Reworked after feedback that v4 cards were oversized and the black/yellow header clashed with the logo. Header and footer are deep midnight navy (#0b1226, from the logo's navy) with a white call button; yellow only appears in the logo badge. Larger logo (56px), lighter headings (Poppins 500-600, smaller sizes), two-column hero with the manager's photo, 6-per-row compact category cards, small carousel slides, Kalam shown as a visible sub-line under each section heading.

## Design v6
Added: thin auto-scrolling highlights ticker above the header (pauses on hover, static for reduced motion); icons (call, WhatsApp, email, map pin) instead of words; floating WhatsApp and call buttons; stats strip, four-step process, safety banner and a dark customer-reviews carousel on the home page; new pages: How it works, Reviews (with review form), Stay safe, and one page per service category (12). Total 54 pages.
Reviews: none are invented. `data/reviews.json` is empty, so the section shows an honest empty state. Reviews sent from the site go to the "Reviews" sheet as Pending; set Status to Approved and the live site shows them (Code.gs `?action=reviews`). Mock-tested only.

## Hero banners
Ten banners in an auto-advancing scroll-snap slider at the top of the home hero (arrows, dots, pause button, swipe; autoplay off for reduced motion). They are original, code-generated placeholders built from the asset library: seven services (PAN card, passport, Aadhaar, birth certificate, driving licence, police verification, Aadhaar cash withdrawal), two categories (printing, bills and tickets) and one safety message. Texts use only confirmed service names, no offers or prices. Replace them with the owner's own banners when available (see `banner_html` in `tools/build_site.py`).
