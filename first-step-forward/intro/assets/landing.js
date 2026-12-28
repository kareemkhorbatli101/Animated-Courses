/* The only script on this page. The units' Arabic toggle lives in
   engine.js, which the hub deliberately does not load. */
(function () {
  var b = document.getElementById('ar-toggle');
  function apply(on) {
    document.body.classList.toggle('show-ar', on);
    b.classList.toggle('on', on);
    b.setAttribute('aria-pressed', on ? 'true' : 'false');
    try { localStorage.setItem((window.COURSE_KEY || 'sf') + '.ar', on ? '1' : '0'); } catch (e) { /* file:// may refuse */ }
  }
  var saved = '1';
  try { saved = localStorage.getItem((window.COURSE_KEY || 'sf') + '.ar') || '1'; } catch (e) { /* ditto */ }
  apply(saved === '1');
  b.onclick = function () { apply(!document.body.classList.contains('show-ar')); };
})();