// Runs Code.gs against mocks of the Google services. Not a real-Google test.
const fs = require('fs'), vm = require('vm'), assert = require('assert');
function mk() {
  const rows = [], mails = [], cache = {}, sheets = {};
  const mkSheet = (store) => ({ appendRow: r => store.push(r), setFrozenRows() {}, getLastRow: () => store.length, getDataRange: () => ({ getValues: () => store }) });
  sheets.Enquiries = mkSheet(rows); const revRows = []; let revCreated = false;
  const ctx = {
    SpreadsheetApp: { getActiveSpreadsheet: () => ({ getSheetByName: n => n === 'Enquiries' ? sheets.Enquiries : (revCreated ? sheets.Reviews : null), insertSheet: n => { if (n === 'Reviews') { revCreated = true; sheets.Reviews = mkSheet(revRows); return sheets.Reviews; } return sheets.Enquiries; } }) },
    MailApp: { sendEmail: m => mails.push(m) },
    CacheService: { getScriptCache: () => ({ get: k => cache[k], put: (k, v) => { cache[k] = v; } }) },
    LockService: { getScriptLock: () => ({ waitLock() {}, releaseLock() {} }) },
    ContentService: { MimeType: { JSON: 'json' }, createTextOutput: s => ({ s, setMimeType() { return this; } }) },
    Utilities: { formatDate: () => '261207' }, console };
  vm.createContext(ctx); vm.runInContext(fs.readFileSync(__dirname + '/../apps-script/Code.gs', 'utf8'), ctx);
  const post = (action, payload) => JSON.parse(ctx.doPost({ postData: { contents: JSON.stringify({ action, payload }) } }).s);
  const get = params => JSON.parse(ctx.doGet({ parameter: params }).s);
  return { post, get, rows, mails, revRows };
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
// reviews
t = mk(); const rv = { name: 'Asha', rating: 5, text: 'Bahut accha kaam hua.' };
assert(t.post('submitReview', rv).ok && t.revRows.length === 2 && t.revRows[1][5] === 'Pending', 'review saved as Pending');
assert(t.get({ action: 'reviews' }).reviews.length === 0, 'pending review not public');
t.revRows[1][5] = 'Approved'; const pub = t.get({ action: 'reviews' }).reviews; assert(pub.length === 1 && pub[0].name === 'Asha', 'approved review public');
assert(!t.post('submitReview', { ...rv, rating: 9 }).ok, 'bad rating rejected');
assert(!t.post('submitReview', { ...rv, text: 'call 9876543210 now' }).ok, 'phone number in review rejected');
assert(!t.post('submitReview', { ...rv, name: '' }).ok, 'review needs name');
r = t.post('submitReview', { ...rv, website: 'x' }); assert(r.ok && t.revRows.length === 2, 'review honeypot');
console.log('apps script mock tests: all passed');
