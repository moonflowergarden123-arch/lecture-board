/* 학생 화면 — 12단계 안내 · 질문 복사 · 진행 체크 · 과제 제출 · 만족도 조사 */
(function () {
  'use strict';
  var D = window.SMS_DATA, S = window.SMS;
  var sideEl = document.getElementById('side');
  var stageEl = document.getElementById('stage');
  var current = 1;

  var BIG_CHECK = '<svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>';

  /* ── 사이드바 ── */
  function renderSide() {
    var p = S.getProgress();
    var n = p.done.length;
    var pct = Math.round(n / D.steps.length * 100);
    var st = S.getSettings();
    var html = '<div class="side-top">' +
      '<div class="side-kicker">나의 12단계</div>' +
      '<div class="side-title">' + S.esc(D.meta.title) + '</div>' +
      '<div class="side-sub">완료한 단계는 여기에 체크돼요.</div>' +
      '<div class="progress-bar"><i style="width:' + pct + '%"></i></div>' +
      '<div class="progress-label"><span><b>' + n + '</b> / ' + D.steps.length + ' 완료</span><span>' + (n >= D.steps.length ? '수료 확인 ✓' : pct + '%') + '</span></div>' +
      '</div>';

    D.weeks.forEach(function (w) {
      html += '<div class="week"><div class="week-head"><span class="week-pill">' + S.esc(w.name) + '</span><span class="week-theme">' + S.esc(w.theme) + '</span></div><div class="step-list">';
      w.steps.forEach(function (id) {
        var step = S.stepById(id);
        var done = p.done.indexOf(id) >= 0;
        html += '<div class="step-row' + (id === current ? ' on' : '') + (done ? ' done' : '') + '">' +
          '<button type="button" class="step-main" data-step="' + id + '"' + (id === current ? ' aria-current="step"' : '') + '>' +
          '<span class="step-num">' + S.stepNo(id) + '</span><span class="step-ttl">' + S.esc(step.title) + '</span></button>' +
          '<button type="button" class="step-check' + (done ? ' done' : '') + '" data-check="' + id + '" aria-label="' + S.stepNo(id) + '단계 완료 표시" aria-pressed="' + (done ? 'true' : 'false') + '"><span class="box">' + S.ICON.check + '</span></button>' +
          '</div>';
      });
      html += '</div></div>';
    });

    html += '<div class="side-foot">' +
      '<div class="side-code">참여 코드 <b>' + S.esc(st.code) + '</b></div>' +
      '<div class="side-note">진행 상황은 이 브라우저에 저장돼요.</div>' +
      '<a class="side-link" href="teacher.html">강사 화면 →</a>' +
      '</div>';
    sideEl.innerHTML = html;

    var steps = sideEl.querySelectorAll('.step-main');
    for (var i = 0; i < steps.length; i++) {
      steps[i].addEventListener('click', function () { S.goStep(this.getAttribute('data-step')); });
    }
    var checks = sideEl.querySelectorAll('.step-check');
    for (var j = 0; j < checks.length; j++) {
      checks[j].addEventListener('click', function () { toggleDone(Number(this.getAttribute('data-check'))); });
    }
  }

  function toggleDone(id) {
    var p = S.getProgress();
    var idx = p.done.indexOf(id);
    if (idx >= 0) p.done.splice(idx, 1); else p.done.push(id);
    S.saveProgress(p);
    renderSide();
    renderStage();
    S.toast(idx >= 0 ? S.stepNo(id) + '단계 완료를 풀었어요' : S.stepNo(id) + '단계를 완료했어요!');
  }

  /* ── 본문 ── */
  function renderStage() {
    var st = S.stepById(current);
    var wk = S.weekById(st.week);
    var p = S.getProgress();
    var done = p.done.indexOf(st.id) >= 0;
    var html = '';
    var sec = 0;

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

    /* 1. 이렇게 해요 */
    sec++;
    html += '<section class="block"><h2 class="block-title"><span class="dot-ico">' + sec + '</span>이렇게 해요</h2><ol class="flow-list">';
    st.flow.forEach(function (f) { html += '<li>' + S.esc(f) + '</li>'; });
    html += '</ol></section>';

    /* 2. 질문 따라하기 */
    if (st.prompts && st.prompts.length) {
      sec++;
      html += '<section class="block"><h2 class="block-title"><span class="dot-ico">' + sec + '</span>질문 따라하기<span class="block-hint">복사한 뒤 [대괄호] 부분만 내 것으로 바꿔요</span></h2>';
      st.prompts.forEach(function (pr, i) {
        html += '<div class="prompt-card"><div class="prompt-head"><span class="prompt-label">' + S.esc(pr.label) + '</span>' +
          '<button type="button" class="copy-btn" data-copy-idx="' + i + '">' + S.ICON.copy + ' 복사</button></div>' +
          '<pre class="prompt-text">' + S.esc(pr.text) + '</pre></div>';
      });
      html += '</section>';
    }

    /* 3. 바로 열기 */
    if (st.links && st.links.length) {
      sec++;
      html += '<section class="block"><h2 class="block-title"><span class="dot-ico">' + sec + '</span>바로 열기</h2><div class="link-row">';
      st.links.forEach(function (l) {
        var ext = /^https?:/i.test(l.url);
        html += '<a class="link-btn" href="' + S.esc(l.url) + '"' + (ext ? ' target="_blank" rel="noopener"' : '') + '>' +
          S.ICON.spark + S.esc(l.label) + (ext ? ' ' + S.ICON.ext : '') + '</a>';
      });
      html += '</div></section>';
    }

    /* 12단계: 만족도 조사 */
    if (st.id === 12) {
      sec++;
      html += '<section class="block"><h2 class="block-title"><span class="dot-ico">' + sec + '</span>마지막 할 일</h2><div class="link-row">' +
        '<button type="button" class="btn btn-primary" id="stageSurveyBtn">만족도 조사 참여하기</button>' +
        '<a class="btn btn-ghost" href="gallery.html">작품 감상 보기</a>' +
        '</div></section>';
    }

    /* 스스로 확인 */
    html += '<div class="self-check"><b>스스로 확인</b><span>' + S.esc(st.check) + '</span></div>';

    if (p.done.length >= D.steps.length) {
      html += '<div class="complete-note">' + S.ICON.check + ' 12단계를 모두 마쳤어요 — 수료 확인! 3월의 나에게 보내는 다짐을 꼭 남겨 보세요.</div>';
    }

    /* 이전 / 다음 / 완료 */
    html += '<div class="stage-actions">' +
      '<button type="button" class="done-btn' + (done ? ' done' : '') + '" id="doneBtn" aria-pressed="' + (done ? 'true' : 'false') + '">' + (done ? S.ICON.check + ' 이 단계 끝냈어요' : '이 단계 끝났어요') + '</button>' +
      '<div class="pager">' +
        '<button type="button" class="pg-btn" id="prevBtn"' + (current === 1 ? ' disabled' : '') + '>' + S.ICON.left + ' 이전</button>' +
        '<span class="pg-count"><b>' + current + '</b> / ' + D.steps.length + '</span>' +
        '<button type="button" class="pg-btn next" id="nextBtn"' + (current === D.steps.length ? ' disabled' : '') + '>다음 ' + S.ICON.right + '</button>' +
      '</div>' +
      '</div>';

    html += '</div>';
    stageEl.innerHTML = html;

    S.bindCopyButtons(stageEl, function (idx) { return st.prompts[Number(idx)] ? st.prompts[Number(idx)].text : ''; });

    var doneBtn = document.getElementById('doneBtn');
    if (doneBtn) doneBtn.addEventListener('click', function () { toggleDone(st.id); });
    var prev = document.getElementById('prevBtn');
    var next = document.getElementById('nextBtn');
    if (prev) prev.addEventListener('click', function () { if (current > 1) S.goStep(current - 1); });
    if (next) next.addEventListener('click', function () { if (current < D.steps.length) S.goStep(current + 1); });
    var ssb = document.getElementById('stageSurveyBtn');
    if (ssb) ssb.addEventListener('click', openSurveyModal);
  }

  /* ── 과제 제출 ── */
  function openSubmitModal() {
    var st = S.getSettings();
    var prog = S.getProgress();
    var cur = current;
    var opts = D.steps.map(function (s) {
      return '<option value="' + s.id + '"' + (s.id === cur ? ' selected' : '') + '>' + S.stepNo(s.id) + ' ' + S.esc(s.title) + '</option>';
    }).join('');

    var body =
      (!st.acceptSubmissions ? '<div class="notice notice-amber">지금은 강사가 제출을 잠시 멈춰 두었어요. 조금 뒤에 다시 시도해 주세요.</div>' : '') +
      '<div class="form-row">' +
        '<div class="field"><label for="subNick">닉네임<span class="req">*</span></label>' +
          '<input class="input" id="subNick" type="text" maxlength="20" placeholder="예: 별님 01" autocomplete="off" value="' + S.esc(prog.nickname) + '">' +
          '<span class="hint">진짜 이름 · 학교 이름은 쓰지 않아요.</span></div>' +
        '<div class="field"><label for="subStep">단계</label><select class="select" id="subStep">' + opts + '</select></div>' +
      '</div>' +
      '<div class="field"><span class="lbl">작품 유형<span class="req">*</span></span>' +
        '<div class="seg" id="subType">' +
          '<label><input type="radio" name="subType" value="web" checked><span>웹 작품(HTML)</span></label>' +
          '<label><input type="radio" name="subType" value="summary"><span>탐구 요약</span></label>' +
          '<label><input type="radio" name="subType" value="timetable"><span>시간표</span></label>' +
        '</div></div>' +
      '<div class="field"><label for="subTitle">제목<span class="req">*</span></label>' +
        '<input class="input" id="subTitle" type="text" maxlength="70" placeholder="예: 나의 21일 시간표" autocomplete="off"></div>' +
      '<div class="field" data-type="web"><label for="subLink">링크 주소 (선택)</label>' +
        '<input class="input" id="subLink" type="url" placeholder="https://..." autocomplete="off">' +
        '<span class="hint">제미나이 · 구글 문서에서 만든 작품 주소가 있으면 여기에 넣어요.</span></div>' +
      '<div class="field" data-type="web"><label for="subHtml">코드 붙여넣기 (선택)</label>' +
        '<textarea class="textarea" id="subHtml" rows="5" placeholder="웹카드 코드를 그대로 붙여넣어도 돼요. 링크가 있으면 비워 두어도 됩니다."></textarea></div>' +
      '<div class="field" data-type="text"><label for="subContent">내용<span class="req">*</span></label>' +
        '<textarea class="textarea" id="subContent" rows="6" placeholder="탐구 요약이나 시간표 내용을 붙여넣어 주세요."></textarea>' +
        '<span class="hint">줄바꿈은 그대로 보여요.</span></div>' +
      '<div class="form-err" id="subErr"></div>' +
      '<div class="notice notice-blue" style="margin:14px 0 0">제출한 작품은 이 브라우저의 시범 저장소에 남아요. 강사가 <b>공개 승인</b>을 누르면 작품 감상에 전시됩니다.</div>';

    var footer = '<button class="btn btn-ghost" type="button" data-act="cancel">취소</button>' +
      '<button class="btn btn-primary" type="button" id="subSubmit"' + (!st.acceptSubmissions ? ' disabled' : '') + '>제출하기</button>';

    S.openModal({
      title: '과제 제출',
      sub: '닉네임과 번호로만 남겨요. 진짜 이름은 쓰지 않아요.',
      body: body,
      footer: footer,
      onMount: function (el, close) {
        var errEl = el.querySelector('#subErr');
        function showErr(msg) { errEl.textContent = msg; errEl.classList.add('show'); }

        function syncType() {
          var type = el.querySelector('input[name="subType"]:checked').value;
          var webFields = el.querySelectorAll('.field[data-type="web"]');
          var txtFields = el.querySelectorAll('.field[data-type="text"]');
          for (var i = 0; i < webFields.length; i++) webFields[i].hidden = (type !== 'web');
          for (var j = 0; j < txtFields.length; j++) txtFields[j].hidden = (type === 'web');
          errEl.classList.remove('show');
        }
        el.querySelector('#subType').addEventListener('change', syncType);
        syncType();

        el.querySelector('[data-act="cancel"]').addEventListener('click', close);

        var submitBtn = el.querySelector('#subSubmit');
        if (submitBtn) submitBtn.addEventListener('click', function () {
          var nick = el.querySelector('#subNick').value.trim();
          var stepId = Number(el.querySelector('#subStep').value);
          var type = el.querySelector('input[name="subType"]:checked').value;
          var title = el.querySelector('#subTitle').value.trim();
          var link = type === 'web' ? el.querySelector('#subLink').value.trim() : '';
          var html = type === 'web' ? el.querySelector('#subHtml').value.trim() : '';
          var content = type === 'web' ? '' : el.querySelector('#subContent').value.trim();

          if (!nick) return showErr('닉네임을 적어 주세요. 예: 별님 01');
          if (!title) return showErr('제목을 적어 주세요.');
          if (type === 'web') {
            if (!link && !html) return showErr('링크 주소나 코드 중 하나는 꼭 넣어 주세요.');
            if (link && !/^https?:\/\//i.test(link)) return showErr('링크 주소는 http:// 또는 https:// 로 시작해야 해요.');
          } else if (!content) {
            return showErr('내용을 붙여넣어 주세요.');
          }

          S.addSub({
            id: S.uid(), nickname: nick, step: stepId, type: type, title: title,
            link: link, html: html, content: content,
            createdAt: new Date().toISOString(), approved: false, seed: false
          });
          var p = S.getProgress(); p.nickname = nick; S.saveProgress(p);

          S.openModal({
            title: '제출 완료',
            body: '<div class="done-view"><div class="big">' + BIG_CHECK + '</div><h4>제출 완료!</h4>' +
              '<p>"' + S.esc(title) + '" 작품을 올렸어요.<br>강사가 확인하고 <b>공개 승인</b>을 누르면 <b>작품 감상</b>에 전시돼요.</p>' +
              '<div class="btn-wrap"><a class="btn btn-primary" href="gallery.html">작품 감상 보기</a>' +
              '<button class="btn btn-ghost" type="button" data-act="close">닫기</button></div></div>',
            onMount: function (e2, close2) {
              e2.querySelector('[data-act="close"]').addEventListener('click', close2);
            }
          });
          S.toast('제출했어요!');
        });
      }
    });
  }

  /* ── 만족도 조사 ── */
  function openSurveyModal() {
    var st = S.getSettings();
    if (st.surveyUrl) {
      S.openModal({
        title: '만족도 조사',
        sub: '수업은 어떠셨나요? 솔직한 한마디가 다음 수업을 만듭니다.',
        body: '<p style="font-size:15px;font-weight:600;color:var(--ink2);line-height:1.65">아래 버튼을 누르면 조사 페이지가 새 창에서 열려요.</p>' +
          '<code class="qr-url" style="margin-top:10px">' + S.esc(st.surveyUrl) + '</code>',
        footer: '<button class="btn btn-ghost" type="button" data-act="close">닫기</button>' +
          '<a class="btn btn-primary" href="' + S.esc(st.surveyUrl) + '" target="_blank" rel="noopener">만족도 조사 열기 ' + S.ICON.ext + '</a>',
        onMount: function (el, close) {
          el.querySelector('[data-act="close"]').addEventListener('click', close);
        }
      });
    } else {
      S.openModal({
        title: '만족도 조사',
        sub: '수업은 어떠셨나요? 솔직한 한마디가 다음 수업을 만듭니다.',
        body: '<div class="notice notice-amber">시범 버전 · 아직 조사 링크가 등록되지 않았어요.</div>' +
          '<p style="font-size:15px;font-weight:600;color:var(--ink2);line-height:1.65">강사가 <b>운영 관리</b> 화면의 "만족도 조사 링크"에 주소를 넣으면, 이 버튼이 바로 그 설문으로 연결돼요.</p>',
        footer: '<button class="btn btn-primary" type="button" data-act="close">알겠어요</button>',
        onMount: function (el, close) {
          el.querySelector('[data-act="close"]').addEventListener('click', close);
        }
      });
    }
  }

  /* ── 시작 ── */
  function renderAll() {
    current = S.hashStep();
    renderSide();
    renderStage();
  }

  document.getElementById('submitBtn').addEventListener('click', openSubmitModal);
  document.getElementById('surveyBtn').addEventListener('click', openSurveyModal);

  window.addEventListener('hashchange', function () {
    current = S.hashStep();
    renderSide();
    renderStage();
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });

  window.addEventListener('storage', function () {
    renderSide();
    renderStage();
  });
  document.addEventListener('visibilitychange', function () {
    if (!document.hidden) { renderSide(); renderStage(); }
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
