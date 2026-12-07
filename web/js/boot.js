/* Runs before first paint so the saved language and theme apply without a flash. */
(function () {
  try {
    if (localStorage.getItem('pc_lang') === 'en') document.documentElement.lang = 'en';
    var t = localStorage.getItem('pc_theme');
    if (t === 'dark' || t === 'light') document.documentElement.setAttribute('data-theme', t);
    else if (window.matchMedia && matchMedia('(prefers-color-scheme: dark)').matches) document.documentElement.setAttribute('data-theme', 'dark');
  } catch (e) {}
})();
