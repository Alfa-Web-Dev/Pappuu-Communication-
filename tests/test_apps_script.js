// Runs Code.gs against mocks of the Google services. Not a real-Google test.
const fs = require('fs'), vm = require('vm'), assert = require('assert');
function mk() {
  const rows = [], mails = [], cache = {};
  const sheet = { appendRow: r => rows.push(r), setFrozenRows() {}, getLastRow: () => rows.length };
  const ctx = {
    SpreadsheetApp: { getActiveSpreadsheet: () => ({ getSheetByName: () => sheet, insertSheet: () => sheet }) },
    MailApp: { sendEmail: m => mails.push(m) },
    CacheService: { getScriptCache: () => ({ get: k => cache[k], put: (k, v) => { cache[k] = v; } }) },
    LockService: { getScriptLock: () => ({ waitLock() {}, releaseLock() {} }) },
    ContentService: { MimeType: { JSON: 'json' }, createTextOutput: s => ({ s, setMimeType() { return this; } }) },
    Utilities: { formatDate: () => '261207' }, console };
  vm.createContext(ctx); vm.runInContext(fs.readFileSync(__dirname + '/../apps-script/Code.gs', 'utf8'), ctx);
  const post = (action, payload) => JSON.parse(ctx.doPost({ postData: { contents: JSON.stringify({ action, payload }) } }).s);
  return { post, rows, mails };
}
const good = { name: 'Ravi Kumar', mobile: '9876543210', service: 'pan_card', message: 'PAN card banwana hai' };
let t = mk(); let r = t.post('submitEnquiry', good);
assert(r.ok && t.rows.length === 1 && t.mails.length === 1, 'valid enquiry saved and emailed');
assert.strictEqual(t.mails[0].to, 'pappu.communication.csc@gmail.com');
t = mk(); assert(!t.post('submitEnquiry', { ...good, mobile: '12345' }).ok, 'bad mobile rejected');
assert(!t.post('submitEnquiry', { ...good, name: '' }).ok, 'empty name rejected');
assert(!t.post('submitEnquiry', { ...good, message: 'my otp is 1234' }).ok, 'otp text rejected');
assert(!t.post('nope', good).ok, 'unknown action rejected');
r = t.post('submitEnquiry', { ...good, website: 'spam.com' }); assert(r.ok && t.rows.length === 0 && t.mails.length === 0, 'honeypot saves nothing');
t = mk(); t.post('submitEnquiry', { ...good, message: '=HYPERLINK("x")' }); assert(t.rows[0][5].startsWith("'="), 'formula neutralised');
t = mk(); for (let i = 0; i < 3; i++) assert(t.post('submitEnquiry', good).ok); assert(!t.post('submitEnquiry', good).ok, 'rate limit per mobile');
console.log('apps script mock tests: all passed');
