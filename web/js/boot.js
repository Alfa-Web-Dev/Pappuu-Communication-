/* Runs before first paint: saved language, and the "js" flag that enables scroll-reveal (skipped when the visitor prefers reduced motion). */
(function () {
  var d = document.documentElement;
  try { if (localStorage.getItem('pc_lang') === 'en') d.lang = 'en'; } catch (e) {}
  try { if (!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches)) d.className += ' js'; } catch (e) {}
})();
