/**
 * Pappu Communication: contact form backend (Google Apps Script).
 * Saves each enquiry as a row in the bound Google Sheet and emails the business address.
 * Setup steps: see docs/APPS_SCRIPT_SETUP.md. Never collects OTP, PIN, password or biometrics.
 */
var CONFIG = {
  NOTIFY_EMAIL: 'pappu.communication.csc@gmail.com',
  SHEET_NAME: 'Enquiries',
  MAX_PER_MOBILE_PER_HOUR: 3,
  MAX_PER_HOUR_TOTAL: 60
};
var HEADERS = ['Received at', 'Enquiry ID', 'Name', 'Mobile', 'Service', 'Message', 'Status'];
var REVIEW_HEADERS = ['Received at', 'Review ID', 'Name', 'Rating', 'Review', 'Status'];  // set Status to Approved to publish

function doGet(e) {
  if (e && e.parameter && e.parameter.action === 'reviews') return json_({ ok: true, reviews: approvedReviews_() });
  return json_({ ok: true, service: 'Pappu Communication enquiry API' });
}

function doPost(e) {
  try {
    var body = JSON.parse((e && e.postData && e.postData.contents) || '{}');
    if (body.action === 'submitReview') return submitReview_(body.payload || {});
    if (body.action !== 'submitEnquiry') return json_({ ok: false, error: 'Unknown request.' });
    var p = body.payload || {};
    if (p.website) return json_({ ok: true });                       // honeypot: silently accept bots
    var v = validate_(p);
    if (v) return json_({ ok: false, error: v });
    if (!allow_(clean_(p.mobile, 10))) return json_({ ok: false, error: 'Too many requests. Please call 6201742826.' });
    var lock = LockService.getScriptLock(); lock.waitLock(10000);
    var id;
    try { id = save_(p); } finally { lock.releaseLock(); }
    notify_(id, p);
    return json_({ ok: true });
  } catch (err) {
    return json_({ ok: false, error: 'Something went wrong. Please call 6201742826.' });
  }
}

function clean_(s, max) { return String(s == null ? '' : s).replace(/[\u0000-\u001f]/g, ' ').trim().slice(0, max); }

function validate_(p) {
  if (clean_(p.name, 80).length < 2) return 'Please enter your name.';
  if (!/^[6-9][0-9]{9}$/.test(clean_(p.mobile, 10))) return 'Please enter a valid 10-digit mobile number.';
  if (!clean_(p.message, 500)) return 'Please write your message.';
  if (/\b(otp|pin|password|cvv)\b/i.test(clean_(p.message, 500))) return 'Please do not write an OTP, PIN or password.';
  return null;
}

function allow_(mobile) {
  var cache = CacheService.getScriptCache(), k = 'm_' + mobile, t = 'total';
  var n = Number(cache.get(k) || 0), all = Number(cache.get(t) || 0);
  if (n >= CONFIG.MAX_PER_MOBILE_PER_HOUR || all >= CONFIG.MAX_PER_HOUR_TOTAL) return false;
  cache.put(k, String(n + 1), 3600); cache.put(t, String(all + 1), 3600);
  return true;
}

function sheet_() {
  var ss = SpreadsheetApp.getActiveSpreadsheet(), sh = ss.getSheetByName(CONFIG.SHEET_NAME);
  if (!sh) { sh = ss.insertSheet(CONFIG.SHEET_NAME); sh.appendRow(HEADERS); sh.setFrozenRows(1); }
  return sh;
}

// Spreadsheet formulas: a leading = + - @ is neutralised so a message cannot run as a formula.
function safe_(s) { return /^[=+\-@]/.test(s) ? "'" + s : s; }

function save_(p) {
  var sh = sheet_(), id = 'EQ-' + Utilities.formatDate(new Date(), 'Asia/Kolkata', 'yyMMdd') + '-' + String(sh.getLastRow()).padStart(4, '0');
  sh.appendRow([new Date(), id, safe_(clean_(p.name, 80)), clean_(p.mobile, 10), safe_(clean_(p.service, 60)), safe_(clean_(p.message, 500)), 'New']);
  return id;
}

function notify_(id, p) {
  MailApp.sendEmail({
    to: CONFIG.NOTIFY_EMAIL,
    subject: 'New enquiry ' + id + ' - ' + clean_(p.name, 80),
    body: 'Enquiry ' + id + '\nName: ' + clean_(p.name, 80) + '\nMobile: ' + clean_(p.mobile, 10) + '\nService: ' + (clean_(p.service, 60) || '-') + '\n\n' + clean_(p.message, 500)
  });
}

function submitReview_(p) {
  if (p.website) return json_({ ok: true });
  var name = clean_(p.name, 60), text = clean_(p.text, 400), rating = Number(p.rating);
  if (name.length < 2) return json_({ ok: false, error: 'Please enter your name.' });
  if (!(rating >= 1 && rating <= 5) || rating % 1 !== 0) return json_({ ok: false, error: 'Please choose a rating.' });
  if (text.length < 5) return json_({ ok: false, error: 'Please write your experience.' });
  if (/\b(otp|pin|password|cvv)\b/i.test(text) || /[0-9]{10}/.test(text)) return json_({ ok: false, error: 'Please do not include an OTP, PIN or phone number.' });
  var cache = CacheService.getScriptCache(), n = Number(cache.get('rev_total') || 0);
  if (n >= 20) return json_({ ok: false, error: 'Too many reviews right now. Please try later.' });
  cache.put('rev_total', String(n + 1), 3600);
  var lock = LockService.getScriptLock(); lock.waitLock(10000);
  var id;
  try {
    var ss = SpreadsheetApp.getActiveSpreadsheet(), sh = ss.getSheetByName('Reviews');
    if (!sh) { sh = ss.insertSheet('Reviews'); sh.appendRow(REVIEW_HEADERS); sh.setFrozenRows(1); }
    id = 'RV-' + Utilities.formatDate(new Date(), 'Asia/Kolkata', 'yyMMdd') + '-' + String(sh.getLastRow()).padStart(4, '0');
    sh.appendRow([new Date(), id, safe_(name), rating, safe_(text), 'Pending']);
  } finally { lock.releaseLock(); }
  MailApp.sendEmail({ to: CONFIG.NOTIFY_EMAIL, subject: 'New review ' + id + ' (' + rating + '/5) awaiting approval', body: name + '\n' + rating + '/5\n\n' + text + '\n\nTo publish: open the Reviews sheet and set Status to Approved.' });
  return json_({ ok: true });
}

function approvedReviews_() {
  var sh = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Reviews');
  if (!sh) return [];
  var rows = sh.getDataRange().getValues().slice(1), out = [];
  for (var i = rows.length - 1; i >= 0 && out.length < 12; i--) {
    if (String(rows[i][5]) === 'Approved') out.push({ name: String(rows[i][2]), rating: Number(rows[i][3]), text: String(rows[i][4]).replace(/^'/, '') });
  }
  return out;
}

function json_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
