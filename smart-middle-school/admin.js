/* 운영 관리 — 설정(참여 코드 · 조사 링크 · 제출 받기) · 현황 · 제출물 승인/삭제 · CSV · QR */
(function () {
  'use strict';
  var D = window.SMS_DATA, S = window.SMS;
  var statsEl = document.getElementById('stats');
  var filtersEl = document.getElementById('filters');
  var tbodyEl = document.getElementById('tbody');
  var codeInput = document.getElementById('codeInput');
  var surveyInput = document.getElementById('surveyInput');
  var acceptSwitch = document.getElementById('acceptSwitch');
  var acceptState = document.getElementById('acceptState');

  var filter = 'all';

  var FILTERS = [
    { key: 'all', label: '전체' },
    { key: 'approved', label: '공개 승인' },
    { key: 'waiting', label: '승인 대기' }
  ];

  var STAT_ICONS = {
    total: '<svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 5h16v14H4z"/><path d="M8 9h8M8 13h8M8 17h5"/></svg>',
    students: '<svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="8" r="3.4"/><path d="M2.5 20c1.2-3.4 3.6-5 6.5-5s5.3 1.6 6.5 5"/><circle cx="17.5" cy="9.5" r="2.4"/><path d="M16 15.2c2.6.2 4.4 1.7 5.3 4.3"/></svg>',
    approved: '<svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M7.8 12.4l2.9 2.9 5.6-6"/></svg>',
    web: '<svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="14" rx="2"/><path d="M3 9h18M8 21h8"/></svg>'
  };

  function counts(list) {
    return {
      all: list.length,
      approved: list.filter(function (s) { return s.approved; }).length,
      waiting: list.filter(function (s) { return !s.approved; }).length
    };
  }

  function renderSettings() {
    var st = S.getSettings();
    if (document.activeElement !== codeInput) codeInput.value = st.code;
    if (document.activeElement !== surveyInput) surveyInput.value = st.surveyUrl;
    acceptSwitch.setAttribute('aria-checked', st.acceptSubmissions ? 'true' : 'false');
    acceptState.textContent = st.acceptSubmissions ? '지금 받고 있어요' : '지금은 받지 않아요';
  }

  function renderStats(list) {
    var nick = {};
    list.forEach(function (s) { if (s.nickname) nick[s.nickname] = true; });
    var items = [
      { k: '전체 제출', v: list.length, unit: '건', icon: STAT_ICONS.total },
      { k: '참여 학생', v: Object.keys(nick).length, unit: '명', icon: STAT_ICONS.students },
      { k: '공개 승인', v: list.filter(function (s) { return s.approved; }).length, unit: '건', icon: STAT_ICONS.approved },
      { k: '웹 작품', v: list.filter(function (s) { return s.type === 'web'; }).length, unit: '건', icon: STAT_ICONS.web }
    ];
    statsEl.innerHTML = items.map(function (it) {
      return '<div class="stat"><span class="stat-i">' + it.icon + '</span>' +
        '<div class="stat-k">' + it.k + '</div>' +
        '<div class="stat-v">' + it.v + '<small>' + it.unit + '</small></div></div>';
    }).join('');
  }

  function renderFilters(list) {
    var c = counts(list);
    filtersEl.innerHTML = FILTERS.map(function (f) {
      return '<button type="button" class="fpill' + (filter === f.key ? ' on' : '') + '" data-filter="' + f.key + '">' +
        f.label + '<span class="n">' + c[f.key] + '</span></button>';
    }).join('');
    var btns = filtersEl.querySelectorAll('.fpill');
    for (var i = 0; i < btns.length; i++) {
      btns[i].addEventListener('click', function () { filter = this.getAttribute('data-filter'); renderAll(); });
    }
  }

  function renderTable(list) {
    var shown = list.filter(function (s) {
      if (filter === 'approved') return s.approved;
      if (filter === 'waiting') return !s.approved;
      return true;
    });
    if (!shown.length) {
      tbodyEl.innerHTML = '<tr class="empty-row"><td colspan="7">조건에 맞는 제출물이 없어요.</td></tr>';
      return;
    }
    tbodyEl.innerHTML = shown.map(function (s) {
      var status = s.approved
        ? '<span class="status status-on">공개 중</span>'
        : '<span class="status status-wait">승인 대기</span>';
      var toggleLabel = s.approved ? '숨기기' : '공개 승인';
      var toggleClass = s.approved ? 'btn-ghost' : 'btn-primary';
      return '<tr data-id="' + S.esc(s.id) + '">' +
        '<td>' + status + '</td>' +
        '<td><div class="t-title">' + S.esc(s.title) + (s.seed ? '<span class="seed-badge">시범 예시</span>' : '') + '</div></td>' +
        '<td><span class="t-nick">' + S.esc(s.nickname) + '</span></td>' +
        '<td><span class="type-chip t-' + S.esc(s.type) + '">' + S.esc(S.typeLabel(s.type)) + '</span></td>' +
        '<td>' + S.stepNoLabel(s.step) + '</td>' +
        '<td class="t-time">' + S.fmtDate(s.createdAt) + '</td>' +
        '<td><div class="t-actions">' +
          '<button type="button" class="btn btn-sm btn-ghost" data-act="preview">미리보기</button>' +
          '<button type="button" class="btn btn-sm ' + toggleClass + '" data-act="toggle">' + toggleLabel + '</button>' +
          '<button type="button" class="btn btn-sm btn-ghost" data-act="delete" aria-label="삭제" title="삭제">' + S.ICON.trash + '</button>' +
        '</div></td>' +
        '</tr>';
    }).join('');
  }

  function findSub(id) {
    var list = S.getSubs();
    for (var i = 0; i < list.length; i++) if (list[i].id === id) return list[i];
    return null;
  }

  tbodyEl.addEventListener('click', function (e) {
    var btn = e.target.closest ? e.target.closest('button[data-act]') : null;
    if (!btn) return;
    var tr = btn.closest('tr');
    var id = tr ? tr.getAttribute('data-id') : null;
    var sub = findSub(id);
    if (!sub) return;
    var act = btn.getAttribute('data-act');

    if (act === 'preview') {
      S.previewModal(sub);
    } else if (act === 'toggle') {
      var next = !sub.approved;
      S.updateSub(id, { approved: next });
      renderAll();
      S.toast(next ? '"' + sub.title + '" 작품을 공개 승인했어요. 작품 감상에 전시됩니다.' : '"' + sub.title + '" 작품을 숨겼어요.');
    } else if (act === 'delete') {
      S.confirmDialog({
        title: '제출물 삭제',
        message: '"' + sub.title + '" (' + sub.nickname + ') 제출물을 삭제할까요? 삭제하면 되돌릴 수 없어요.',
        okLabel: '삭제',
        danger: true
      }).then(function (ok) {
        if (!ok) return;
        S.removeSub(id);
        renderAll();
        S.toast('삭제했어요.');
      });
    }
  });

  /* ── 설정 저장 ── */
  document.getElementById('codeSave').addEventListener('click', function () {
    var v = codeInput.value.trim();
    if (!v) { S.toast('참여 코드를 입력해 주세요.'); codeInput.focus(); return; }
    S.setSettings({ code: v });
    codeInput.value = v;
    renderSettings();
    S.toast('참여 코드를 ' + v + '(으)로 저장했어요.');
  });
  codeInput.addEventListener('keydown', function (e) { if (e.key === 'Enter') document.getElementById('codeSave').click(); });

  document.getElementById('surveySave').addEventListener('click', function () {
    var v = surveyInput.value.trim();
    if (v && !/^https?:\/\//i.test(v)) { S.toast('주소는 https:// 로 시작해야 해요.'); surveyInput.focus(); return; }
    S.setSettings({ surveyUrl: v });
    renderSettings();
    S.toast(v ? '만족도 조사 링크를 저장했어요.' : '만족도 조사 링크를 비웠어요. 학생 화면에는 "준비 중" 안내가 보여요.');
  });
  surveyInput.addEventListener('keydown', function (e) { if (e.key === 'Enter') document.getElementById('surveySave').click(); });

  acceptSwitch.addEventListener('click', function () {
    var st = S.getSettings();
    var next = !st.acceptSubmissions;
    S.setSettings({ acceptSubmissions: next });
    renderSettings();
    S.toast(next ? '이제 학생 제출을 받아요.' : '제출 받기를 멈췄어요. 학생 화면에서 제출 버튼이 잠깁니다.');
  });

  /* ── QR / CSV ── */
  document.getElementById('qrBtn').addEventListener('click', function () { S.openQrModal(); });
  document.getElementById('qrBtn2').addEventListener('click', function () { S.openQrModal(); });
  document.getElementById('csvBtn').addEventListener('click', function () { S.exportCsv(S.getSubs()); });

  function renderAll() {
    var list = S.getSubs();
    renderSettings();
    renderStats(list);
    renderFilters(list);
    renderTable(list);
  }

  window.addEventListener('storage', renderAll);
  document.addEventListener('visibilitychange', function () { if (!document.hidden) renderAll(); });

  renderAll();
})();
