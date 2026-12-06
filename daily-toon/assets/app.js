/* 현주강사의 일상툰 — 공통 동작 */
(function () {
  'use strict';

  var EP = 'ep1';
  var K_POS = 'dt:pos:' + EP;      // 0~1
  var K_READ = 'dt:read:' + EP;    // '1'
  var K_LIKE = 'dt:like:' + EP;    // 누른 적 있으면 '1'
  var K_MUSIC = 'dt:music';        // '1' / '0'

  function ls(key, val) {
    try {
      if (val === undefined) return localStorage.getItem(key);
      localStorage.setItem(key, val);
    } catch (e) { /* 사생활 보호 모드 등 */ }
    return null;
  }

  function toast(msg, face) {
    var el = document.getElementById('toast');
    if (!el) return;
    var span = el.querySelector('.toast-msg');
    if (span) span.textContent = msg; else el.textContent = msg;
    el.classList.toggle('with-face', !!face);
    el.classList.add('show');
    clearTimeout(el._t);
    el._t = setTimeout(function () { el.classList.remove('show'); }, 2400);
  }

  /* ── 배경음악 ───────────────────────── */
  var audio = document.getElementById('bgm');
  var musicBtn = document.getElementById('musicBtn');

  function paintMusic(on) {
    if (!musicBtn) return;
    musicBtn.setAttribute('aria-pressed', on ? 'true' : 'false');
    musicBtn.setAttribute('aria-label', on ? '배경음악 끄기' : '배경음악 켜기');
    musicBtn.querySelector('.label').textContent = on ? '음악 끄기' : '음악 켜기';
  }

  if (audio && musicBtn) {
    audio.volume = 0.32;
    musicBtn.addEventListener('click', function () {
      if (audio.paused) {
        audio.play().then(function () {
          paintMusic(true);
          ls(K_MUSIC, '1');
        }).catch(function () {
          paintMusic(false);
          toast('음악을 재생할 수 없어요. 다시 눌러 주세요.');
        });
      } else {
        audio.pause();
        paintMusic(false);
        ls(K_MUSIC, '0');
      }
    });
    // 페이지를 넘겨도 음악 상태를 기억 (브라우저가 막으면 조용히 실패)
    if (ls(K_MUSIC) === '1') {
      audio.play().then(function () { paintMusic(true); }).catch(function () { paintMusic(false); });
    }
    paintMusic(!audio.paused);
  }

  /* ── 공감 (기기당 1회) ──────────────── */
  var likeBtn = document.getElementById('likeBtn');
  if (likeBtn) {
    var base = parseInt(likeBtn.getAttribute('data-base') || '0', 10);
    var liked = ls(K_LIKE) === '1';
    var countEl = likeBtn.querySelector('.count');
    if (liked) likeBtn.classList.add('done');

    if (!liked) {
      likeBtn.addEventListener('click', function () {
        if (ls(K_LIKE) === '1') return;
        ls(K_LIKE, '1');
        likeBtn.classList.add('done');
        countEl.textContent = String(base + 1);
        toast('공감 고마워요! 큰 힘이 돼요 ♥', true);
      });
    }
    countEl.textContent = String(base + (liked ? 1 : 0));
  }

  /* ── 읽은 위치 기억 ─────────────────── */
  var rail = document.querySelector('.progress-rail i');
  var resuming = false;
  var scrolled = false;

  function ratio() {
    var h = document.documentElement;
    var max = h.scrollHeight - h.clientHeight;
    return max > 0 ? Math.min(1, Math.max(0, h.scrollTop / max)) : 0;
  }

  function savePos() {
    if (resuming) return;
    var r = ratio();
    if (!scrolled && r < 0.03) return;   // 아직 안 내려간 상태로 저장값을 지우지 않는다
    ls(K_POS, String(r));
    if (r >= 0.92) ls(K_READ, '1');
  }

  if (rail) {
    var tick = false;
    window.addEventListener('scroll', function () {
      scrolled = true;
      var r = ratio();
      rail.style.width = (r * 100).toFixed(1) + '%';
      if (!tick) {
        tick = true;
        requestAnimationFrame(function () { savePos(); tick = false; });
      }
    }, { passive: true });
    rail.style.width = (ratio() * 100).toFixed(1) + '%';
    window.addEventListener('pagehide', savePos);
    document.addEventListener('visibilitychange', function () {
      if (document.visibilityState === 'hidden') savePos();
    });
  }

  /* ── 이어보기 ───────────────────────── */
  var pill = document.getElementById('resume');
  if (pill) {
    var saved = parseFloat(ls(K_POS) || '0');
    if (saved > 0.04 && saved < 0.95 && ls(K_READ) !== '1') {
      var pct = Math.round(saved * 100);
      pill.querySelector('b').textContent = pct + '%';
      setTimeout(function () { pill.classList.add('show'); }, 600);
      setTimeout(function () {
        if (!pill._used) pill.classList.remove('show');
      }, 12000);
    }
    pill.querySelector('.go').addEventListener('click', function () {
      pill._used = true;
      resuming = true;
      var target = ratio() === 0 ? saved : saved;
      var max = document.documentElement.scrollHeight - document.documentElement.clientHeight;
      window.scrollTo({ top: Math.round(max * target), behavior: 'smooth' });
      pill.classList.remove('show');
      setTimeout(function () { resuming = false; }, 900);
    });
    pill.querySelector('.reset').addEventListener('click', function () {
      pill._used = true;
      resuming = true;
      ls(K_POS, '0');
      window.scrollTo({ top: 0, behavior: 'smooth' });
      pill.classList.remove('show');
      setTimeout(function () { resuming = false; }, 900);
    });
  }

  /* ── 공유 ───────────────────────────── */
  var pageTitle = '현주강사의 일상툰 · 1화 낮엔 블룸의 택소노미, 밤엔 115,900원';
  var pageText = '부모교육 강사에서 AI 강사로 — 종일 입시 공부하고 돌아온 현주강사의 현실 귀갓길';

  var shareBtn = document.getElementById('shareBtn');
  if (shareBtn) {
    shareBtn.addEventListener('click', function () {
      var url = location.href.split('#')[0];
      if (navigator.share) {
        navigator.share({ title: pageTitle, text: pageText, url: url }).catch(function () {});
      } else if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(url).then(function () {
          toast('링크를 복사했어요. 카톡에 붙여 넣어 주세요!');
        }).catch(function () { toast('주소창의 주소를 복사해 주세요.'); });
      } else {
        toast('주소창의 주소를 복사해 주세요.');
      }
    });
  }

  var copyBtn = document.getElementById('copyBtn');
  if (copyBtn) {
    copyBtn.addEventListener('click', function () {
      var url = location.href.split('#')[0];
      function done() { toast('링크를 복사했어요. 카톡에 붙여 넣어 주세요!'); }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(url).then(done).catch(fallback);
      } else { fallback(); }
      function fallback() {
        var ta = document.createElement('textarea');
        ta.value = url;
        ta.style.position = 'fixed';
        ta.style.opacity = '0';
        document.body.appendChild(ta);
        ta.select();
        try { document.execCommand('copy'); done(); }
        catch (e) { toast('주소창의 주소를 복사해 주세요.'); }
        document.body.removeChild(ta);
      }
    });
  }

  /* ── 목록 화면: 진행률 표시 ─────────── */
  var bar = document.getElementById('cardProgress');
  var state = document.getElementById('cardState');
  var cta = document.querySelector('.ep-cta');
  if (bar && state) {
    var r = parseFloat(ls(K_POS) || '0');
    if (ls(K_READ) === '1' || r >= 0.92) {
      bar.style.width = '100%';
      state.textContent = '✓ 읽음';
      state.classList.add('read');
      if (cta) cta.firstChild.textContent = '다시 보기 ';
    } else if (r > 0.04) {
      bar.style.width = Math.round(r * 100) + '%';
      state.textContent = '이어보기 ' + Math.round(r * 100) + '%';
      if (cta) cta.firstChild.textContent = '이어서 읽기 ';
    } else {
      state.textContent = '처음부터';
    }
  }
})();
