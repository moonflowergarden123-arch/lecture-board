/* 강사 화면 — 4주 12단계 강사 대본 · 시연 포인트 · 실습 질문 복사 · 학생 접속 QR */
(function () {
  'use strict';
  var D = window.SMS_DATA, S = window.SMS;
  var sideEl = document.getElementById('side');
  var stageEl = document.getElementById('stage');
  var current = 1;

  var CHEV = '<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg>';

  document.getElementById('qrBtn').addEventListener('click', function () { S.openQrModal(); });

  function renderSide() {
    var html = '<div class="side-top">' +
      '<div class="side-kicker">4주 과정 · 12단계</div>' +
      '<div class="side-title">' + S.esc(D.meta.title) + '</div>' +
      '<div class="side-sub">' + S.esc(D.meta.format) + '</div>' +
      '</div>';
    D.weeks.forEach(function (w) {
      html += '<div class="week"><div class="week-head"><span class="week-pill">' + S.esc(w.name) + '</span><span class="week-theme">' + S.esc(w.theme) + '</span></div><div class="step-list">';
      w.steps.forEach(function (id) {
        var st = S.stepById(id);
        html += '<div class="step-row' + (id === current ? ' on' : '') + '">' +
          '<button type="button" class="step-main" data-step="' + id + '"' + (id === current ? ' aria-current="step"' : '') + '>' +
          '<span class="step-num">' + S.stepNo(id) + '</span><span class="step-ttl">' + S.esc(st.title) + '</span></button></div>';
      });
      html += '</div></div>';
    });
    html += '<div class="side-foot">' +
      '<div class="side-note">방향키 ← → 로도 단계를 넘길 수 있어요.</div>' +
      '<a class="side-link" href="index.html">학생 화면 열기 →</a>' +
      '</div>';
    sideEl.innerHTML = html;
    var btns = sideEl.querySelectorAll('.step-main');
    for (var i = 0; i < btns.length; i++) {
      btns[i].addEventListener('click', function () { S.goStep(this.getAttribute('data-step')); });
    }
  }

  function renderStage() {
    var st = S.stepById(current);
    var wk = S.weekById(st.week);
    var t = st.teacher;
    var html = '';

    html += '<div class="stage-card">';
    html += '<div class="crumb"><span class="pill pill-week">' + S.esc(wk.name) + '</span>' +
      '<span class="pill pill-kind" data-kind="' + S.esc(st.kind) + '">' + S.esc(st.kind) + '</span>' +
      '<span class="crumb-theme">' + S.esc(wk.theme) + '</span>' +
      '<span class="crumb-count">' + current + ' / ' + D.steps.length + '</span></div>';

    html += '<h1 class="stage-title"><span class="tno">' + S.stepNo(st.id) + '</span>' + S.esc(st.title) + '</h1>';
    html += '<div class="meta-row">' +
      '<span class="chip chip-blue"><svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.2 2"/></svg>' + S.esc(wk.name + ' ' + st.time) + '</span>' +
      '<span class="chip">' + st.minutes + '분</span>' +
      '<span class="chip">' + S.esc(st.kind) + '</span>' +
      '</div>';

    html += '<div class="goal-grid">' +
      '<div class="goal goal-why"><span class="goal-label"><span class="goal-ico">?</span>왜 하는지</span><p>' + S.esc(st.why) + '</p></div>' +
      '<div class="goal goal-gain"><span class="goal-label"><span class="goal-ico">✓</span>끝나고 얻는 것</span><p>' + S.esc(st.gain) + '</p></div>' +
      '</div>';

    html += '<div class="acc-list">';

    /* 1. 강사 대본 */
    html += '<div class="acc open" data-acc="0">' +
      '<button type="button" class="acc-head" aria-expanded="true"><span class="acc-chev">' + CHEV + '</span><span>강사 대본</span><span class="acc-tag">말로 하는 안내</span><span class="acc-count">' + t.script.length + '단락</span></button>' +
      '<div class="acc-body">';
    t.script.forEach(function (s) {
      html += '<div class="script-item"><span class="script-tag">' + S.esc(s.t) + '</span><p>' + S.esc(s.text) + '</p></div>';
    });
    html += '</div></div>';

    /* 2. 시연 포인트 */
    html += '<div class="acc open" data-acc="1">' +
      '<button type="button" class="acc-head" aria-expanded="true"><span class="acc-chev">' + CHEV + '</span><span>시연 포인트</span><span class="acc-tag">진행 팁</span><span class="acc-count">' + t.tips.length + '가지</span></button>' +
      '<div class="acc-body"><ul class="tip-list">';
    t.tips.forEach(function (tip) { html += '<li>' + S.esc(tip) + '</li>'; });
    html += '</ul></div></div>';

    /* 3. 실습 프롬프트 */
    html += '<div class="acc open" data-acc="2">' +
      '<button type="button" class="acc-head" aria-expanded="true"><span class="acc-chev">' + CHEV + '</span><span>실습 프롬프트</span><span class="acc-tag">원클릭 복사</span><span class="acc-count">' + t.prompts.length + '개</span></button>' +
      '<div class="acc-body">';
    t.prompts.forEach(function (p, i) {
      html += '<div class="prompt-card"><div class="prompt-head"><span class="prompt-label">' + S.esc(p.label) + '</span>' +
        '<button type="button" class="copy-btn" data-copy-idx="' + i + '">' + S.ICON.copy + ' 복사</button></div>' +
        '<pre class="prompt-text">' + S.esc(p.text) + '</pre></div>';
    });
    html += '</div></div></div>';

    /* 이전 / 다음 */
    html += '<div class="stage-actions">' +
      '<button type="button" class="pg-btn" id="prevBtn"' + (current === 1 ? ' disabled' : '') + '>' + S.ICON.left + ' 이전</button>' +
      '<button type="button" class="pg-btn next" id="nextBtn"' + (current === D.steps.length ? ' disabled' : '') + '>다음 ' + S.ICON.right + '</button>' +
      '<div class="pager"><span class="pg-count"><b>' + current + '</b> / ' + D.steps.length + '</span></div>' +
      '</div>';

    html += '</div>';

    stageEl.innerHTML = html;

    /* 접기/펼치기 */
    var heads = stageEl.querySelectorAll('.acc-head');
    for (var i = 0; i < heads.length; i++) {
      heads[i].addEventListener('click', function () {
        var acc = this.parentNode;
        var open = acc.classList.toggle('open');
        this.setAttribute('aria-expanded', open ? 'true' : 'false');
      });
    }
    /* 복사 버튼 */
    S.bindCopyButtons(stageEl, function (idx) { return t.prompts[Number(idx)] ? t.prompts[Number(idx)].text : ''; });
    /* 이전 / 다음 */
    var prev = document.getElementById('prevBtn');
    var next = document.getElementById('nextBtn');
    if (prev) prev.addEventListener('click', function () { if (current > 1) S.goStep(current - 1); });
    if (next) next.addEventListener('click', function () { if (current < D.steps.length) S.goStep(current + 1); });
  }

  function renderAll() {
    current = S.hashStep();
    renderSide();
    renderStage();
  }

  window.addEventListener('hashchange', function () {
    current = S.hashStep();
    renderSide();
    renderStage();
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });

  document.addEventListener('keydown', function (e) {
    if (document.body.classList.contains('modal-open')) return;
    var tag = (e.target && e.target.tagName || '').toLowerCase();
    if (tag === 'input' || tag === 'textarea' || tag === 'select' || e.altKey || e.ctrlKey || e.metaKey) return;
    if (e.key === 'ArrowRight' && current < D.steps.length) S.goStep(current + 1);
    else if (e.key === 'ArrowLeft' && current > 1) S.goStep(current - 1);
  });

  renderAll();
})();
