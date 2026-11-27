/* 우아호흡 — 화면 안내 호흡 타이머 (외부 파일 없음, 소리는 WebAudio로 합성) */
(function () {
  var box = document.getElementById('breath');
  if (!box) return;
  var $ = function (id) { return document.getElementById(id); };
  var circle = $('b-circle'), label = $('b-label'), count = $('b-count'), btn = $('b-start'), minSel = $('b-min'), snd = $('b-sound');
  var phases = JSON.parse(box.getAttribute('data-phases'));
  var running = false, timers = [], idx = 0, cycles = 0, leftSec = 0, phaseEnd = 0, ctx = null;
  function today() { var d = new Date(); return d.getFullYear() + '-' + (d.getMonth() + 1) + '-' + d.getDate(); }
  function getToday() { try { var o = JSON.parse(localStorage.getItem('wooabreath') || '{}'); return o.d === today() ? o.s : 0; } catch (e) { return 0; } }
  function addToday(s) { try { localStorage.setItem('wooabreath', JSON.stringify({ d: today(), s: getToday() + s })); } catch (e) {} showToday(); }
  function showToday() { $('b-today').textContent = Math.round(getToday() / 60) + '분'; }
  function fmt(s) { return Math.floor(s / 60) + ':' + ('0' + (s % 60)).slice(-2); }
  function tone(kind) {
    if (!snd.checked) return;
    try {
      ctx = ctx || new (window.AudioContext || window.webkitAudioContext)();
      var o = ctx.createOscillator(), g = ctx.createGain(), f = kind === 'in' ? 392 : kind === 'hold' ? 330 : 294;
      o.type = 'sine'; o.frequency.value = f; o.connect(g); g.connect(ctx.destination);
      var t = ctx.currentTime; g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(0.06, t + 0.08); g.gain.exponentialRampToValueAtTime(0.0001, t + 0.7);
      o.start(t); o.stop(t + 0.75);
    } catch (e) {}
  }
  function clearAll() { timers.forEach(clearTimeout); timers = []; }
  function stop(done) {
    clearAll(); running = false; btn.textContent = '시작'; circle.style.transition = 'transform .6s ease'; circle.style.transform = 'scale(.55)';
    label.textContent = done ? '수고하셨어요' : '시작을 누르세요'; count.textContent = '';
  }
  function runPhase() {
    if (!running) return;
    if (leftSec <= 0) { addToday(0); stop(true); return; }
    var p = phases[idx], dur = p[1], kind = p[2];
    label.textContent = p[0]; tone(kind);
    circle.style.transition = 'transform ' + dur + 's linear';
    if (kind === 'in') circle.style.transform = 'scale(1)'; else if (kind === 'out') circle.style.transform = 'scale(.55)';
    var n = 0;
    (function tick() {
      if (!running) return;
      count.textContent = Math.ceil(dur - n);
      $('b-left').textContent = fmt(Math.max(0, leftSec));
      if (n >= dur) { addToday(dur); idx = (idx + 1) % phases.length; if (idx === 0) { cycles++; $('b-cycles').textContent = cycles + '회'; } runPhase(); return; }
      n++; leftSec--;
      timers.push(setTimeout(tick, 1000));
    })();
  }
  function start() {
    cycles = 0; idx = 0; $('b-cycles').textContent = '0회'; leftSec = parseInt(minSel.value, 10) * 60;
    running = true; btn.textContent = '멈춤';
    circle.style.transition = 'none'; circle.style.transform = 'scale(.55)'; void circle.offsetWidth;
    runPhase();
  }
  btn.addEventListener('click', function () { running ? stop(false) : start(); });
  var pick = document.getElementById('pick');
  if (pick) pick.addEventListener('click', function (e) {
    var a = e.target.closest('a[data-phases]'); if (!a) return; e.preventDefault();
    if (running) stop(false);
    phases = JSON.parse(a.getAttribute('data-phases')); box.setAttribute('data-phases', a.getAttribute('data-phases'));
    Array.prototype.forEach.call(pick.children, function (c) { c.classList.remove('on'); }); a.classList.add('on');
  });
  showToday();
})();
