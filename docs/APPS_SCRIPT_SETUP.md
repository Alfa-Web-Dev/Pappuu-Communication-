# Contact form setup (Google Apps Script)

The website works without this: until `apiUrl` is set, the form offers a prefilled WhatsApp message and a call button.
This backend has only been tested against mocks (`node tests/test_apps_script.js`), not on real Google. Test one real submission after deploying.

1. Sign in with the Google account that should own the data. Create a Google Sheet named "Pappu Communication Enquiries".
2. In the Sheet: Extensions > Apps Script. Replace the code with `apps-script/Code.gs` and save.
3. Deploy > New deployment > type Web app. Execute as: Me. Who has access: Anyone. Deploy and approve the permissions (Sheet and Gmail sending).
4. Copy the Web app URL (ends in `/exec`) into `web/js/config.js` as `apiUrl`, then push.
5. Submit the contact form once. Check a new row in the "Enquiries" tab and an email at pappu.communication.csc@gmail.com.

After any change to Code.gs, use Deploy > Manage deployments > edit > New version.
Limits: Apps Script mail quota applies; the script also caps 3 enquiries per mobile per hour and 60 per hour overall.
