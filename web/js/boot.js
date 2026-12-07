/* Runs before first paint so the saved language applies without a flash. */
(function () {
  try { if (localStorage.getItem('pc_lang') === 'en') document.documentElement.lang = 'en'; } catch (e) {}
})();
