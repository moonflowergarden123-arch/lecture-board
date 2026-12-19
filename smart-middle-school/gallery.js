/* 작품 감상 — 공개 승인된 작품 카드 · 종류별 거르기 · 미리보기/실행 · HTML 다운로드 */
(function () {
  'use strict';
  var S = window.SMS;
  var gridEl = document.getElementById('grid');
  var filtersEl = document.getElementById('filters');
  var emptyEl = document.getElementById('empty');
  var countEl = document.getElementById('gCount');
  var filter = 'all';

  var FILTERS = [
    { key: 'all', label: '전체' },
    { key: 'web', label: '웹 작품' },
    { key: 'summary', label: '탐구 요약' },
    { key: 'timetable', label: '시간표' }
  ];

  function approvedList() { return S.getSubs().filter(function (s) { return s.approved; }); }

  function findSub(id) {
    var list = S.getSubs();
    for (var i = 0; i < list.length; i++) if (list[i].id === id) return list[i];
    return null;
  }

  function fitPreviews() {
    var boxes = gridEl.querySelectorAll('.work-preview');
    for (var i = 0; i < boxes.length; i++) {
      var box = boxes[i];
      var ifr = box.querySelector('iframe');
      if (!ifr) continue;
      var w = box.clientWidth || 380;
      var pw = Number(ifr.getAttribute('data-pw')) || 1000;
      ifr.style.width = pw + 'px';
      ifr.style.height = Math.round(pw * 0.625) + 'px';
      ifr.style.transform = 'scale(' + (w / pw) + ')';
    }
  }

  function render() {
    var all = approvedList();
    var list = all.filter(function (s) { return filter === 'all' || s.type === filter; });
    countEl.textContent = all.length;

    filtersEl.innerHTML = FILTERS.map(function (f) {
      var n = f.key === 'all' ? all.length : all.filter(function (s) { return s.type === f.key; }).length;
      return '<button type="button" class="fpill' + (filter === f.key ? ' on' : '') + '" data-filter="' + f.key + '">' +
        f.label + '<span class="n">' + n + '</span></button>';
    }).join('');
    var fb = filtersEl.querySelectorAll('.fpill');
    for (var i = 0; i < fb.length; i++) {
      fb[i].addEventListener('click', function () { filter = this.getAttribute('data-filter'); render(); });
    }

    if (!list.length) {
      gridEl.innerHTML = '';
      emptyEl.hidden = false;
      return;
    }
    emptyEl.hidden = true;

    gridEl.innerHTML = list.map(function (s) {
      return '<article class="work-card" data-id="' + S.esc(s.id) + '">' +
        '<div class="work-preview" data-open="' + S.esc(s.id) + '" title="눌러서 크게 보기">' +
          '<span class="work-type">' + S.esc(S.typeLabel(s.type)) + '</span>' +
          '<iframe sandbox="allow-scripts" tabindex="-1" aria-hidden="true" referrerpolicy="no-referrer" data-pw="' + (s.html ? 1000 : 640) + '" title="' + S.esc(s.title) + ' 미리보기"></iframe>' +
        '</div>' +
        '<div class="work-body">' +
          '<div class="work-tags">' + (s.seed ? '<span class="seed-tag">시범 예시</span>' : '') + '</div>' +
          '<h3 class="work-title">' + S.esc(s.title) + '</h3>' +
          '<p class="work-meta">' + S.esc(s.nickname) + ' · ' + S.stepNoLabel(s.step) + ' · ' + S.fmtDate(s.createdAt) + '</p>' +
          '<div class="work-actions">' +
            '<button type="button" class="btn btn-primary" data-act="open">' + S.ICON.play + ' 미리보기 / 실행</button>' +
            '<button type="button" class="btn btn-ghost" data-act="dl">' + S.ICON.download + ' HTML 다운로드</button>' +
          '</div>' +
        '</div>' +
      '</article>';
    }).join('');

    var cards = gridEl.querySelectorAll('.work-card');
    for (var c = 0; c < cards.length; c++) {
      var sub = findSub(cards[c].getAttribute('data-id'));
      var ifr = cards[c].querySelector('iframe');
      if (sub && ifr) ifr.srcdoc = S.buildStandaloneHtml(sub);
    }
    requestAnimationFrame(fitPreviews);
  }

  gridEl.addEventListener('click', function (e) {
    var card = e.target.closest ? e.target.closest('.work-card') : null;
    if (!card) return;
    var sub = findSub(card.getAttribute('data-id'));
    if (!sub) return;
    var btn = e.target.closest('button[data-act]');
    if (btn && btn.getAttribute('data-act') === 'dl') { S.downloadWorkHtml(sub); return; }
    // 카드 미리보기 영역 또는 "미리보기 / 실행" 버튼
    if ((btn && btn.getAttribute('data-act') === 'open') || e.target.closest('.work-preview')) {
      S.previewModal(sub);
    }
  });

  var rafId = null;
  window.addEventListener('resize', function () {
    if (rafId) cancelAnimationFrame(rafId);
    rafId = requestAnimationFrame(fitPreviews);
  });
  window.addEventListener('storage', render);
  document.addEventListener('visibilitychange', function () { if (!document.hidden) render(); });

  render();
})();
