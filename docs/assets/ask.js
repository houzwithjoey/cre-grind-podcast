// "Ask further": a slide-out panel on the right edge of every page.
// It sends your question, with the page and your spot in the episode as context,
// to a new Claude chat in another tab. No API key or server needed.
(function () {
  var store = {
    get: function (k) { try { return window.localStorage.getItem(k); } catch (e) { return null; } },
    set: function (k, v) { try { window.localStorage.setItem(k, v); } catch (e) {} }
  };
  var isDM = location.pathname.indexOf('/deal-makers/') !== -1;
  var show = isDM ? 'CRE Deal Makers' : 'The CRE Grind';
  var h1 = document.querySelector('main h1, article h1, h1');
  var title = (h1 && h1.textContent.trim()) || document.title;
  var audio = document.querySelector('.player audio');

  function mmss(t) {
    t = Math.floor(t || 0);
    var h = Math.floor(t / 3600), m = Math.floor((t % 3600) / 60), s = t % 60;
    return (h ? h + ':' + String(m).padStart(2, '0') : m) + ':' + String(s).padStart(2, '0');
  }

  var tab = document.createElement('button');
  tab.className = 'ask-tab';
  tab.type = 'button';
  tab.setAttribute('aria-controls', 'ask-panel');
  tab.setAttribute('aria-expanded', 'false');
  tab.textContent = 'Ask further';

  var panel = document.createElement('aside');
  panel.className = 'ask-panel';
  panel.id = 'ask-panel';
  panel.setAttribute('aria-label', 'Ask further');
  panel.innerHTML =
    '<div class="ask-head"><span class="ask-title">Ask further</span>' +
    '<button type="button" class="ask-close" aria-label="Close">&times;</button></div>' +
    '<p class="ask-about"><span class="ask-lbl">About</span> <span class="ask-what"></span></p>' +
    (audio ? '<label class="ask-check"><input type="checkbox" checked> Include where I am in the episode (<span class="ask-time">0:00</span>)</label>' : '') +
    '<textarea rows="6" placeholder="What would you like to dig into? For example: walk me through that pref math again with a 7% current pay."></textarea>' +
    '<button type="button" class="ask-go">Ask Claude</button>' +
    '<p class="ask-note">Opens a new Claude chat in another tab, with this page as context. Ctrl or Cmd + Enter to send.</p>' +
    '<div class="ask-recent"></div>';

  document.body.appendChild(tab);
  document.body.appendChild(panel);

  var box = panel.querySelector('textarea');
  var check = panel.querySelector('.ask-check input');
  var timeEl = panel.querySelector('.ask-time');
  panel.querySelector('.ask-what').textContent = show + ' · ' + title;

  function open(v) {
    panel.classList.toggle('open', v);
    document.body.classList.toggle('ask-open', v);
    tab.setAttribute('aria-expanded', v ? 'true' : 'false');
    if (v) { if (timeEl) timeEl.textContent = mmss(audio.currentTime); setTimeout(function () { box.focus(); }, 150); }
  }
  tab.addEventListener('click', function () { open(!panel.classList.contains('open')); });
  panel.querySelector('.ask-close').addEventListener('click', function () { open(false); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && panel.classList.contains('open')) open(false); });
  if (audio) audio.addEventListener('timeupdate', function () {
    if (timeEl && panel.classList.contains('open')) timeEl.textContent = mmss(audio.currentTime);
  });

  var recentKey = 'cregrind-ask-recent';
  function recent() { try { return JSON.parse(store.get(recentKey) || '[]'); } catch (e) { return []; } }
  function drawRecent() {
    var r = recent(), el = panel.querySelector('.ask-recent');
    el.innerHTML = '';
    if (!r.length) return;
    var h = document.createElement('p'); h.className = 'ask-lbl'; h.textContent = 'Recent questions'; el.appendChild(h);
    r.slice(0, 5).forEach(function (q) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'ask-prev'; b.textContent = q;
      b.addEventListener('click', function () { box.value = q; box.focus(); });
      el.appendChild(b);
    });
  }
  drawRecent();

  function send() {
    var q = box.value.trim();
    if (!q) { box.focus(); return; }
    var lines = ['I\'m reading/listening to "' + title + '" from ' + show + ', a CRE podcast: ' + location.href];
    if (audio && check && check.checked && audio.currentTime > 1) lines.push('I\'m at ' + mmss(audio.currentTime) + ' in the episode.');
    lines.push('The page has the show notes and sources. Keep the answer brief and concise: a few short sentences or bullets, with numbers where they help. Flag anything in the episode that looks out of date.');
    lines.push('', 'My question: ' + q);
    window.open('https://claude.ai/new?q=' + encodeURIComponent(lines.join('\n')), '_blank', 'noopener');
    var r = recent().filter(function (x) { return x !== q; }); r.unshift(q); store.set(recentKey, JSON.stringify(r.slice(0, 5)));
    box.value = ''; drawRecent();
  }
  panel.querySelector('.ask-go').addEventListener('click', send);
  box.addEventListener('keydown', function (e) { if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) { e.preventDefault(); send(); } });
})();
