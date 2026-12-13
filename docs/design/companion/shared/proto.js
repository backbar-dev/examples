// Companion prototypes: the only script. It switches the companion's tabs,
// opens and closes the companion (Escape closes it and focus returns to the
// control that opened it), and copies or fills the sign-in code. A page
// loaded with #open starts with the companion open, for the screenshots.
(function () {
  var opener = null;
  function setOpen(open, from) {
    document.body.classList.toggle('comp-open', open);
    document.querySelectorAll('[data-open-companion]').forEach(function (b) { b.setAttribute('aria-expanded', String(open)); });
    var panel = document.getElementById('companion');
    if (panel) panel.toggleAttribute('inert', !open && panel.hasAttribute('data-closable'));
    if (open) { opener = from || opener; var h = document.querySelector('#companion h2'); if (h && from) { h.tabIndex = -1; h.focus(); } }
    else if (opener) { opener.focus(); }
  }
  document.addEventListener('click', function (e) {
    var t = e.target.closest('[data-open-companion],[data-close-companion],[data-tab],[data-copy],[data-fill]');
    if (!t) return;
    if (t.hasAttribute('data-open-companion')) { setOpen(!document.body.classList.contains('comp-open'), t); }
    if (t.hasAttribute('data-close-companion')) { setOpen(false); }
    if (t.hasAttribute('data-tab')) {
      var comp = t.closest('.comp');
      comp.querySelectorAll('[data-tab]').forEach(function (b) { b.setAttribute('aria-selected', String(b === t)); });
      comp.querySelectorAll('[data-panel]').forEach(function (p) { p.hidden = p.getAttribute('data-panel') !== t.getAttribute('data-tab'); });
    }
    if (t.hasAttribute('data-copy') && navigator.clipboard) { navigator.clipboard.writeText(t.getAttribute('data-copy')).catch(function () {}); }
    if (t.hasAttribute('data-fill')) { var f = document.getElementById('code'); if (f) { f.value = t.getAttribute('data-fill'); if (document.body.classList.contains('medium') && window.matchMedia('(max-width: 700px)').matches) setOpen(false); f.focus(); } }
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && document.body.classList.contains('comp-open') && document.getElementById('companion').hasAttribute('data-closable')) setOpen(false);
  });
  if (document.body.classList.contains('auto-open') && window.matchMedia('(max-width: 700px)').matches) document.body.classList.remove('comp-open');
  if (location.hash === '#open') setOpen(true);
  else setOpen(document.body.classList.contains('comp-open'));
})();
