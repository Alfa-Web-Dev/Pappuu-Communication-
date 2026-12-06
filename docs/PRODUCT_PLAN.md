# Pappu Communication: Product Plan (Stage 1)

Status: planning only. No application code has been written or deployed yet.

## 1. What the posters confirm

Verified facts (used everywhere, nothing else is assumed):

| Item | Value |
|---|---|
| Business name | Pappu Communication |
| Location | Gadwa Chowk (poster 2 spells it गढ़वा चौक). No district, state or street address is printed. |
| Phone | 6201742826 |
| Official email | pappu.communication.csc@gmail.com (user-supplied; public contact only, not an admin login) |
| Manager shown on poster 2 | Pappu Kumar |
| Tagline | "सेवा ही हमारा संकल्प है" / "Fast Service... Better Service..." |
| Telecom logos | Jio, Airtel, Vi, BSNL (service wording not printed) |

Visual identity from the posters: bold red and navy lettering, green and saffron tricolour accents, dense tile grid of services. The new design keeps navy, green and saffron, with a calmer premium layout.

Not on the posters, so left blank until the owner supplies it: street address, working hours, WhatsApp number (assumed same as phone, to be confirmed), logo file, any government fee, any processing time, any eligibility rule, any required-documents list.

## 2. Service catalogue

`services.seed.json` holds every service read from both posters (52 entries after merging duplicates such as the repeated PAN Card tile). Each entry carries the exact poster wording, English and Hindi names, a category and a certainty flag.

Description, required documents, eligibility, government fee, service charge, processing estimate and instructions are deliberately `null`. The admin dashboard will let the owner fill these in, and a service stays hidden from the public site until it is marked published. Services flagged `unclear` or `unreadable` need the owner to confirm what they are (see section 11).

Items you listed that are not visible on either poster (income certificate, scanning, typing) are recorded under `requested_but_not_on_either_poster`. They can be added as services by the owner.

## 3. Recommended architecture

Your preferred ecosystem is Google Sheets, Apps Script and GitHub. This is workable for a single small shop. Proposed shape:

- Frontend: static site on GitHub Pages. Plain HTML, CSS and ES-module JavaScript, no build step. Hindi/English via JSON language files. PWA manifest and service worker. Charts drawn as SVG by our own code, so there are no third-party dependencies.
- Backend: one Google Apps Script web app, bound to a private Google Spreadsheet that acts as the database. The script runs as the owner. The frontend talks to it with `fetch` POST requests carrying JSON as `text/plain` (this avoids CORS pre-flight, which Apps Script does not support).
- Files: no customer identity documents are uploaded in version 1. Staff collect documents in person. If uploads are added later they go to a private Drive folder and are never served publicly.
- Receipts: HTML receipt layout printed to PDF by the browser (Print > Save as PDF). No paid PDF service.
- Backup: a daily time-driven Apps Script trigger copies the spreadsheet to a dated backup in the owner's Drive and keeps the last N copies. Recovery means restoring from a copy; a restore procedure will be documented and tested.
- Email: Apps Script `MailApp` (free quota is limited, roughly 100 recipients per day on a consumer Google account). It sends from the account that owns the script. If that account is not pappu.communication.csc@gmail.com, mail will come from another address unless a send-as alias is set up. Email notifications will not be described as working until a real test mail is received.
- WhatsApp: click-to-chat links (`wa.me`). No paid WhatsApp Business API.

Optional paid or external items (not required): custom domain (about a yearly fee), SMS or WhatsApp API for automatic status messages, a real database host if the shop outgrows Sheets.

## 4. Honest limitations of this stack

These are real, and I would rather state them now than discover them later.

1. Password hashing. Apps Script has no bcrypt or Argon2. Options: (a) Google Sign-In for admin, checked against an allow-list of staff Google accounts, so we store no passwords at all (recommended); (b) salted, iterated HMAC-SHA256 hashing in script, which is weaker and slow. I will not store plaintext passwords in either case.
2. No IP-based rate limiting. Apps Script web apps cannot see the caller's IP. Rate limiting will be keyed on application ID, mobile number and global request counters using `CacheService`, plus lockouts after failed logins. This slows guessing but is not equal to a real WAF.
3. No custom security headers on GitHub Pages. I can add a Content-Security-Policy `<meta>` tag, escape all output and avoid inline script, but headers like HSTS and frame-ancestors are controlled by GitHub. Cloudflare Pages (free) would allow real headers if you want that later.
4. Sheets has no row-level security. All authorization is enforced inside the Apps Script code on every request, and the spreadsheet itself must never be shared with anyone except the owner. The owner's Google account must have 2-step verification.
5. Scale. Fine for a shop doing hundreds of applications a month. Concurrent writes are protected with `LockService`. Read caching is used for the public catalogue.
6. Sessions. `CacheService` entries last at most 6 hours, so admin sessions are capped at that unless stored in a protected sheet.
7. Testing. I cannot reach your Google account from here, and package installs are disabled in this workspace. I can unit-test all business logic (ID generation, status rules, payment and balance maths, report totals, permissions) by running the script against a mock of the Sheets API in Node. Final end-to-end tests on the real Apps Script deployment and the real GitHub Pages site must be done with you, step by step. I will label which tests ran where.

## 5. Data model (Sheets tabs)

| Tab | Purpose |
|---|---|
| Settings | Business name, phone, email (default pappu.communication.csc@gmail.com), address, hours, WhatsApp, receipt text |
| Users | Staff identity, role (Owner, Manager, Staff), active flag |
| Services / Categories | Bilingual catalogue, fees, publish flag, sort order |
| Customers | Name, mobile, optional details |
| Applications | ID, service, customer, status, assigned staff, timestamps |
| StatusHistory | Every status change; public-visible remarks separate from internal notes |
| Payments | Application, amount, method, type (payment, refund, adjustment), confirmed-by |
| Receipts | Receipt number, linked payment, snapshot of government fee vs service charge |
| Expenses | Category, amount, description, date |
| Notifications | Internal notification centre |
| AuditLog | Who did what and when, append-only |
| Counters | Safe sequential receipt numbers |

Application ID format: `PC-YYMM-XXXXXX` with six random characters from an unambiguous alphabet (not sequential, so IDs cannot be guessed by counting). Tracking requires ID plus the registered mobile number.

Money: all amounts stored as integer paise-safe values. Government fee and business service charge are separate columns everywhere, so reports show business revenue without government fees.

## 6. Roles and permissions

| Capability | Owner | Manager | Staff |
|---|---|---|---|
| View and update applications | Yes | Yes | Yes (assigned or all, owner setting) |
| Confirm payments, issue receipts | Yes | Yes | Only if owner grants |
| Refunds and adjustments | Yes | Yes (logged) | No |
| Expenses | Yes | Yes | No |
| Reports and exports | Yes | Yes | No |
| Services and pricing | Yes | Yes | No |
| Users and settings | Yes | No | No |
| Audit log | Yes | Read | No |

Every one of these is checked in the server code, not only hidden in the interface.

## 7. Security and privacy rules

- Public endpoints return only the published catalogue, application submission, and tracking by ID + mobile. They never return other customers' data, and tracking errors do not reveal whether an ID exists.
- All input validated and length-limited server-side. All output escaped; no `innerHTML` with user data.
- No Aadhaar OTP, banking PIN, password or biometric data is requested anywhere, and the forms will say so.
- Aadhaar numbers are not collected in version 1. If you want an ID reference, we store only the last four digits.
- Audit log is append-only and records logins, status changes, payment confirmations, refunds, exports and settings changes.
- Safe errors: users see a friendly message, details go to the server log.

## 8. Compliance with branding rules

The poster uses CSC and Digital India marks. The new site will not use official logos, will not claim government authorization, and will carry the statement that Pappu Communication is a private service centre and that its receipts are business receipts, not government receipts. If the owner holds a genuine CSC registration, we can add exact wording he is entitled to use.

## 9. Delivery stages and exit tests

Each stage must pass its test before the next starts.

| # | Stage | Exit test |
|---|---|---|
| 1 | Planning (this document) | You confirm decisions in section 11 |
| 2 | Design system and page designs | You approve the look on mobile and desktop |
| 3 | Public site shell, Hindi/English, PWA | Pages render in both languages; layout checked at phone, tablet, desktop widths |
| 4 | Service catalogue and search | Seed data loads; search works in both languages; unpublished services hidden |
| 5 | Application submission and ID generation | Unit tests: valid and invalid input, unique IDs |
| 6 | Tracking | Wrong mobile or ID gives the same neutral error; no cross-customer leakage |
| 7 | Admin login and roles | Permission tests for every action and role |
| 8 | Customers and applications management | Status changes logged; public remarks vs internal notes separated |
| 9 | Service management | Edits appear on public site without code change |
| 10 | Payments and receipts | Partial payment, refund and balance maths tested; printable receipt reviewed |
| 11 | Expenses and financial reports | Totals reconcile to test ledger; CSV export verified |
| 12 | Employees and activity history | Role limits enforced |
| 13 | Analytics | Charts match computed values |
| 14 | Notifications and integrations | Real test email received (otherwise marked not working) |
| 15 | Security review | Checklist run against section 7 |
| 16 | Performance pass | Load time and payload measured |
| 17 | Deployment guide and handover | Done only after your explicit approval |

Deployment (Apps Script publishing, GitHub Pages) needs your Google and GitHub accounts. I will prepare the code and exact steps, and I will not deploy anything without your approval.

## 10. What stays out of scope for now

Automatic SMS or WhatsApp status messages, online payment gateway, Aadhaar-based authentication or biometric capture, public document uploads, any claim of government integration. All of these either cost money, carry legal obligations, or conflict with the privacy rules above.

## 11. Decisions I need from the owner

1. Admin login: Google Sign-In with an allow-list of staff Google accounts (recommended) or custom passwords?
2. Which Google account will own the spreadsheet and script? (It affects who the notification email is sent from.)
3. Street address and working hours for the website and receipts.
4. WhatsApp number: same as 6201742826?
5. For every service marked `unclear` or `unreadable` in the catalogue: what is it, and should it be public?
6. Government fees, service charges, required documents and processing times for the services you want public first. Anything not supplied will show "Contact us for details".
7. Do you have a logo file? If not I will design a simple wordmark.
8. May the manager photo from poster 2 appear on the About page? (Only with his consent.)
9. Should GitHub repo `Alfa-Web-Dev/Pappuu-Communication-` be the project home? This session can only read it. To commit I need push access attached.

## Appendix: Service inventory read from the posters

| # | Category | English | Hindi | Certainty |
|---|---|---|---|---|
| 1 | Passport & Police | Passport | पासपोर्ट | clear |
| 2 | Identity & Cards | PAN Card | पैन कार्ड | clear |
| 3 | Certificates | Birth Certificate | जन्म प्रमाणपत्र | clear |
| 4 | Passport & Police | Police Clearance Certificate (PCC) | पुलिस क्लीयरेंस सर्टिफिकेट (पीसीसी) | unclear |
| 5 | Identity & Cards | Identity Card | पहचान पत्र | unclear |
| 6 | Transport | Driving Licence | ड्राइविंग लाइसेंस | clear |
| 7 | Passport & Police | Police Verification | पुलिस वेरिफिकेशन | clear |
| 8 | Land & Revenue | Parimarjan (Land Record Correction) | परिमार्जन | unclear |
| 9 | Pension | Old Age Pension | वृद्धा पेंशन | unclear |
| 10 | Online Forms & Jobs | All Types of Online Work | सभी प्रकार के ऑनलाइन कार्य | clear |
| 11 | Other Services | Jharkhand High Court Services | झारखण्ड हाईकोर्ट | unclear |
| 12 | Printing & Documents | Photocopy (Photostat) | फोटो स्टेट | clear |
| 13 | Certificates | Character Certificate (Aacharan) | आचरण प्रमाणपत्र | unclear |
| 14 | Certificates | OBC Non-Creamy Layer Certificate | ओबीसी एनसीएल प्रमाणपत्र | clear |
| 15 | Labour, PF & Employment | e-Shram Card Registration | ई-श्रम कार्ड रजिस्ट्रेशन | clear |
| 16 | Other Services | Process Pass | प्रोसेस पास | unclear |
| 17 | Online Forms & Jobs | MCL / Tata Application & Jobs | एमसीएल / टाटा एप्लिकेशन एवं जॉब | clear |
| 18 | Printing & Documents | Letters & Documents (PDF) | लेटर एवं डॉक्यूमेंट | clear |
| 19 | Printing & Documents | Aadhaar Print | आधार प्रिंट | clear |
| 20 | Printing & Documents | PDF Print | पीडीएफ प्रिंट | clear |
| 21 | Land & Revenue | Register II (Land Record) | रजिस्टर 2 | unclear |
| 22 | Identity & Cards | e-DHAM Card | ई-धाम कार्ड | unclear |
| 23 | Other Services | Unreadable service tile (row 5, tile 2) | अस्पष्ट | unreadable |
| 24 | Other Services | C.S. File | सी.एस. फाइल | unclear |
| 25 | Certificates | Caste Receipt | जातीय रसीद | unclear |
| 26 | Land & Revenue | Building / Holding Receipt | भवन पक्का का रसीद | unclear |
| 27 | Land & Revenue | LPC Application | एलपीसी आवेदन | unclear |
| 28 | Other Services | Anumandal Card | अनुमंडल कार्ड | unclear |
| 29 | Pension | Pensioner Life Certificate (Jeevan Praman) | पेंशनभोगी जीवन प्रमाण | clear |
| 30 | Labour, PF & Employment | PF Work | पीएफ का काम | clear |
| 31 | Printing & Documents | Passport-size Photo | पासपोर्ट फोटो | clear |
| 32 | Certificates | Socio-Economic Caste Census | आर्थिक जातीय जनगणना | unclear |
| 33 | Other Services | Logistics Services | लॉजिस्टिक सर्विसेज | unclear |
| 34 | Pension | Pension e-KYC | पेंशन ई-केवाईसी | clear |
| 35 | Identity & Cards | Disability Card | दिव्यांग/डिसेबिलिटी कार्ड | unclear |
| 36 | Labour, PF & Employment | Labour Card | लेबर कार्ड | clear |
| 37 | Certificates | EWS Certificate | ईडब्ल्यूएस प्रमाणपत्र | clear |
| 38 | Farmer Services | Kisan e-KYC | किसान ई-केवाईसी | clear |
| 39 | Other Services | Self-Employment (Swaniyojan) | स्वनियोजन | unclear |
| 40 | Identity & Cards | Aadhaar Correction: Address and Father/Husband Name | आधार कार्ड में पता एवं पति/पिता के नाम में सुधार | clear |
| 41 | Identity & Cards | Aadhaar Card Services | आधार कार्ड सेवा | clear |
| 42 | Banking & Money | Cash Withdrawal via Aadhaar (AePS), All Banks | आधार कार्ड द्वारा सभी बैंकों से पैसा निकासी | clear |
| 43 | Banking & Money | Money Transfer | मनी ट्रांसफर | clear |
| 44 | Identity & Cards | Voter Card | वोटर कार्ड | clear |
| 45 | Identity & Cards | Ration Card | राशन कार्ड | clear |
| 46 | Farmer Services | Farmer Registration | किसान पंजीकरण | clear |
| 47 | Farmer Services | Crop Insurance | फसल बीमा | clear |
| 48 | Bills, Recharge & Tickets | Electricity Bill Payment | बिजली बिल | clear |
| 49 | Bills, Recharge & Tickets | Railway Ticket Booking | रेलवे टिकट | clear |
| 50 | Bills, Recharge & Tickets | Mobile Recharge | मोबाइल रिचार्ज | unclear |
| 51 | Online Forms & Jobs | Online Forms | ऑनलाइन फॉर्म | clear |
| 52 | Other Services | Other Services | अन्य सेवाएं | clear |
