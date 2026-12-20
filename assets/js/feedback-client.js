/* Væringjar II — feedback form for course materials (generic).
 * Markup: <form id="fb" data-course="…" data-material="…"> … </form>
 * Strings: <script type="application/json" id="fb-i18n">{…}</script>
 * Backend: window.VJ_EXAM_ENDPOINT (assets/js/exam-config.js), action "feedback".
 * The email subject is built by the backend: [Відгук · <course>] <material> · <topic> · <rating>/5 · <group>
 */
(function () {
  var f = document.getElementById('fb'); if (!f) return;
  var T = JSON.parse(document.getElementById('fb-i18n').textContent);
  var EP = (window.VJ_EXAM_ENDPOINT || '').trim();
  function $(i) { return document.getElementById(i); }
  function msg(s, err) { var m = $('fb-msg'); m.textContent = s; m.className = 'ex-msg' + (err ? ' ex-err' : ''); }
  if (!EP) { $('fb-closed').hidden = false; f.hidden = true; return; }
  f.addEventListener('submit', function (e) {
    e.preventDefault();
    var text = $('fb-text').value.trim();
    if (text.length < 20) { msg(T.short, 1); return; }
    var r = f.querySelector('input[name=fb-rating]:checked');
    var b = $('fb-send'); b.disabled = true; msg(T.sending);
    fetch(EP, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify({
      action: 'feedback', course: f.dataset.course, material: f.dataset.material, topic: $('fb-topic').value,
      rating: r ? +r.value : 0, name: $('fb-name').value.trim(), group: $('fb-group').value, email: $('fb-email').value.trim(),
      text: text, page: location.href.split('#')[0], website: $('fb-website').value }) })
      .then(function (x) { return x.json(); })
      .then(function (x) { b.disabled = false; if (!x.ok) { msg(x.error || T.fail, 1); return; } f.reset(); msg(T.done); })
      .catch(function () { b.disabled = false; msg(T.fail, 1); });
  });
})();
