/* 공통 도구 — 저장소(시범 버전), 안내창, QR 안내창, 미리보기, 내려받기, 복사, CSV */
(function (global) {
  'use strict';

  var DATA = global.SMS_DATA;
  var KEYS = {
    subs: 'sms2027_submissions_v1',
    settings: 'sms2027_settings_v1',
    progress: 'sms2027_progress_v1'
  };
  var mem = {};

  /* ── 저장소 ── */
  function storeGet(key) {
    try { return global.localStorage.getItem(key); } catch (e) { return mem[key] || null; }
  }
  function storeSet(key, val) {
    try { global.localStorage.setItem(key, val); } catch (e) { mem[key] = val; }
  }
  function read(key, fallback) {
    var raw = storeGet(key);
    if (raw == null) return fallback;
    try { return JSON.parse(raw); } catch (e) { return fallback; }
  }
  function write(key, val) { storeSet(key, JSON.stringify(val)); }

  function getSettings() {
    var s = read(KEYS.settings, null) || {};
    var d = DATA.defaultSettings;
    return {
      code: typeof s.code === 'string' ? s.code : d.code,
      surveyUrl: typeof s.surveyUrl === 'string' ? s.surveyUrl : d.surveyUrl,
      acceptSubmissions: s.acceptSubmissions !== false
    };
  }
  function setSettings(patch) {
    var s = getSettings();
    if (patch.code !== undefined) s.code = patch.code;
    if (patch.surveyUrl !== undefined) s.surveyUrl = patch.surveyUrl;
    if (patch.acceptSubmissions !== undefined) s.acceptSubmissions = !!patch.acceptSubmissions;
    write(KEYS.settings, s);
    return s;
  }

  function seedList() {
    return DATA.demoSamples.map(function (s) { return JSON.parse(JSON.stringify(s)); });
  }
  function getSubs() {
    var list = read(KEYS.subs, null);
    if (!Array.isArray(list)) { list = seedList(); write(KEYS.subs, list); }
    return list;
  }
  function saveSubs(list) { write(KEYS.subs, list); }
  function addSub(sub) { var list = getSubs(); list.unshift(sub); saveSubs(list); return list; }
  function updateSub(id, patch) {
    var list = getSubs();
    for (var i = 0; i < list.length; i++) {
      if (list[i].id === id) { for (var k in patch) if (Object.prototype.hasOwnProperty.call(patch, k)) list[i][k] = patch[k]; }
    }
    saveSubs(list);
    return list;
  }
  function removeSub(id) {
    var list = getSubs().filter(function (s) { return s.id !== id; });
    saveSubs(list);
    return list;
  }

  function getProgress() {
    var p = read(KEYS.progress, null) || {};
    return {
      done: Array.isArray(p.done) ? p.done.map(Number) : [],
      nickname: typeof p.nickname === 'string' ? p.nickname : ''
    };
  }
  function saveProgress(p) { write(KEYS.progress, p); }

  /* ── 작은 도구 ── */
  function esc(s) {
    return String(s == null ? '' : s)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
  }
  function pad2(n) { return n < 10 ? '0' + n : '' + n; }
  function fmtDate(iso) {
    var d = new Date(iso);
    if (isNaN(d.getTime())) return '';
    return d.getFullYear() + '.' + pad2(d.getMonth() + 1) + '.' + pad2(d.getDate()) + ' ' + pad2(d.getHours()) + ':' + pad2(d.getMinutes());
  }
  function uid() { return 'sub-' + Date.now().toString(36) + '-' + Math.random().toString(36).slice(2, 7); }

  function stepById(id) {
    var n = Number(id);
    for (var i = 0; i < DATA.steps.length; i++) if (DATA.steps[i].id === n) return DATA.steps[i];
    return DATA.steps[0];
  }
  function stepNo(id) { var n = Number(id); return n < 10 ? '0' + n : '' + n; }
  function stepNoLabel(id) { return stepNo(id) + '단계'; }
  function weekById(id) {
    for (var i = 0; i < DATA.weeks.length; i++) if (DATA.weeks[i].id === Number(id)) return DATA.weeks[i];
    return DATA.weeks[0];
  }
  function typeLabel(t) { return (DATA.types[t] || { label: String(t || '') }).label; }
  function typeLong(t) { return (DATA.types[t] || { long: String(t || '') }).long; }
  function hashStep() {
    var m = /step=(\d+)/.exec(global.location.hash || '');
    if (!m) return 1;
    return Math.max(1, Math.min(DATA.steps.length, Number(m[1])));
  }
  function goStep(n) {
    var target = Math.max(1, Math.min(DATA.steps.length, Number(n)));
    if (hashStep() === target && /step=/.test(global.location.hash)) {
      global.dispatchEvent(new HashChangeEvent('hashchange'));
    } else {
      global.location.hash = 'step=' + target;
    }
  }

  /* ── 복사 ── */
  function legacyCopy(text) {
    return new Promise(function (resolve, reject) {
      var ta = document.createElement('textarea');
      ta.value = text;
      ta.setAttribute('readonly', '');
      ta.style.position = 'fixed'; ta.style.top = '-1000px'; ta.style.opacity = '0';
      document.body.appendChild(ta);
      ta.select();
      try { document.execCommand('copy'); resolve(); } catch (e) { reject(e); }
      document.body.removeChild(ta);
    });
  }
  function copyText(text) {
    try {
      if (navigator.clipboard && global.isSecureContext) {
        return navigator.clipboard.writeText(text).catch(function () { return legacyCopy(text); });
      }
    } catch (e) { /* 아래 대체 방법 */ }
    return legacyCopy(text);
  }

  /* ── 알림 띠 ── */
  var toastTimer = null;
  function toast(msg) {
    var el = document.getElementById('toast');
    if (!el) { el = document.createElement('div'); el.id = 'toast'; el.setAttribute('role', 'status'); document.body.appendChild(el); }
    el.textContent = msg;
    el.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { el.classList.remove('show'); }, 2300);
  }

  /* ── 안내창 ── */
  var modalEl = null;
  function onModalKey(e) { if (e.key === 'Escape') closeModal(); }
  function closeModal() {
    if (modalEl) { modalEl.remove(); modalEl = null; }
    document.removeEventListener('keydown', onModalKey);
    document.body.classList.remove('modal-open');
  }
  function openModal(opts) {
    closeModal();
    var back = document.createElement('div');
    back.className = 'modal-back';
    back.innerHTML =
      '<div class="modal' + (opts.wide ? ' modal-wide' : '') + '" role="dialog" aria-modal="true" aria-label="' + esc(opts.title || '') + '">' +
        '<div class="modal-head">' +
          '<div class="modal-head-txt"><h3 class="modal-title">' + esc(opts.title || '') + '</h3>' +
            (opts.sub ? '<p class="modal-sub">' + esc(opts.sub) + '</p>' : '') + '</div>' +
          '<button class="modal-x" type="button" aria-label="닫기">' + ICON.x + '</button>' +
        '</div>' +
        '<div class="modal-body">' + (opts.body || '') + '</div>' +
        (opts.footer ? '<div class="modal-foot">' + opts.footer + '</div>' : '') +
      '</div>';
    document.body.appendChild(back);
    document.body.classList.add('modal-open');
    modalEl = back;
    back.addEventListener('mousedown', function (e) { if (e.target === back) closeModal(); });
    back.querySelector('.modal-x').addEventListener('click', closeModal);
    document.addEventListener('keydown', onModalKey);
    if (opts.onMount) opts.onMount(back, closeModal);
    return back;
  }
  function confirmDialog(o) {
    return new Promise(function (resolve) {
      openModal({
        title: o.title,
        body: '<p class="confirm-msg">' + esc(o.message) + '</p>',
        footer: '<button class="btn btn-ghost" type="button" data-act="no">취소</button>' +
                '<button class="btn ' + (o.danger ? 'btn-danger' : 'btn-primary') + '" type="button" data-act="yes">' + esc(o.okLabel || '확인') + '</button>',
        onMount: function (el, close) {
          el.querySelector('[data-act="no"]').addEventListener('click', function () { close(); resolve(false); });
          el.querySelector('[data-act="yes"]').addEventListener('click', function () { close(); resolve(true); });
        }
      });
    });
  }

  /* ── 아이콘 ── */
  var ICON = {
    x: '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>',
    copy: '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h10"/></svg>',
    check: '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>',
    left: '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg>',
    right: '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg>',
    play: '<svg viewBox="0 0 24 24" width="15" height="15" fill="currentColor"><path d="M8 5.5v13a.8.8 0 0 0 1.2.7l10.4-6.5a.8.8 0 0 0 0-1.4L9.2 4.8A.8.8 0 0 0 8 5.5z"/></svg>',
    download: '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v11"/><path d="M7 11l5 5 5-5"/><path d="M5 20h14"/></svg>',
    trash: '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 7h16"/><path d="M9 7V4h6v3"/><path d="M6.5 7l1 13h9l1-13"/></svg>',
    qr: '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h3v3h-3zM20 14v.01M14 20h.01M17 20h4v-4"/></svg>',
    ext: '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M14 4h6v6"/><path d="M20 4l-9 9"/><path d="M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></svg>',
    spark: '<svg viewBox="0 0 24 24" width="15" height="15" fill="currentColor"><path d="M12 2l2.2 6.3L20.5 10l-6.3 2.2L12 18.5l-2.2-6.3L3.5 10l6.3-1.7z"/></svg>'
  };

  /* ── 학생 접속 주소 · QR ── */
  function studentUrl() {
    try {
      if (global.location.protocol === 'file:') return DATA.meta.prodUrl + 'index.html';
      return new URL('index.html', global.location.href).href;
    } catch (e) { return DATA.meta.prodUrl + 'index.html'; }
  }
  function openQrModal() {
    var url = studentUrl();
    var svg = global.SMSQR.svg(url, 230);
    var st = getSettings();
    openModal({
      title: '학생 접속 QR',
      sub: '학생이 휴대폰 카메라로 찍으면 바로 학생 화면이 열립니다.',
      body:
        '<div class="qr-wrap">' +
          '<div class="qr-box">' + svg + '</div>' +
          '<div class="qr-info">' +
            '<div class="qr-row"><span class="qr-k">접속 주소</span><code class="qr-url">' + esc(url) + '</code></div>' +
            '<div class="qr-row"><span class="qr-k">참여 코드</span><b class="qr-code">' + esc(st.code) + '</b></div>' +
            '<p class="qr-note">이 QR은 외부 서비스 없이 이 화면에서 바로 만들어집니다. 주소가 바뀌면 QR도 새 주소로 다시 만들어져요.</p>' +
            '<div class="qr-actions">' +
              '<button class="btn btn-ghost" type="button" id="qrCopy">주소 복사</button>' +
              '<button class="btn btn-primary" type="button" id="qrSave">QR 저장 (SVG)</button>' +
            '</div>' +
          '</div>' +
        '</div>',
      onMount: function (el) {
        el.querySelector('#qrCopy').addEventListener('click', function () {
          copyText(url).then(function () { toast('주소를 복사했어요'); });
        });
        el.querySelector('#qrSave').addEventListener('click', function () {
          downloadFile('smart-middle-school-QR.svg', svg, 'image/svg+xml;charset=utf-8');
          toast('QR을 저장했어요');
        });
      }
    });
  }

  /* ── 내려받기 ── */
  function downloadFile(filename, content, mime) {
    var blob = new Blob([content], { type: mime || 'text/plain;charset=utf-8' });
    var url = URL.createObjectURL(blob);
    var a = document.createElement('a');
    a.href = url; a.download = filename;
    document.body.appendChild(a); a.click();
    setTimeout(function () { document.body.removeChild(a); URL.revokeObjectURL(url); }, 600);
  }

  /* ── 작품을 한 파일로 만들기 / 미리보기 ── */
  function isFullDoc(html) { return /^\s*(<!doctype\s+html|<html[\s>])/i.test(html || ''); }
  function docShell(work, bodyHtml) {
    return '<!DOCTYPE html>\n<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">' +
      '<title>' + esc(work.title) + '</title><style>' +
      'body{margin:0;background:#FFFFFF;color:#0F172A;font-family:"Apple SD Gothic Neo","Malgun Gothic",system-ui,sans-serif;font-size:17px;line-height:1.65;letter-spacing:-.01em;word-break:keep-all;overflow-wrap:anywhere}' +
      '.doc{max-width:760px;margin:0 auto;padding:32px 28px 44px}' +
      '.doc-tag{display:inline-block;background:#EFF6FF;color:#2563EB;font-weight:800;font-size:12.5px;padding:4px 11px;border-radius:999px;margin-bottom:12px}' +
      'h1{font-size:28px;line-height:1.3;letter-spacing:-.02em;margin:0 0 6px}' +
      '.doc-meta{color:#64748B;font-size:14px;margin:0 0 22px}' +
      '.doc-body{white-space:pre-wrap;background:#F8FAFC;border:1px solid #E2E8F0;border-radius:16px;padding:20px 22px;font-size:16.5px}' +
      '</style></head><body><div class="doc"><span class="doc-tag">' + esc(typeLabel(work.type)) + ' · ' + esc(stepNoLabel(work.step)) + '</span>' +
      '<h1>' + esc(work.title) + '</h1><p class="doc-meta">' + esc(work.nickname || '') + ' · ' + esc(fmtDate(work.createdAt)) + '</p>' + bodyHtml + '</div></body></html>';
  }
  function buildStandaloneHtml(work) {
    var html = (work.html || '').trim();
    if (html) {
      if (isFullDoc(html)) return html;
      return docShell(work, '<div class="doc-body" style="white-space:normal">' + html + '</div>');
    }
    var body = '';
    if (work.content) body += '<div class="doc-body">' + esc(work.content) + '</div>';
    if (work.link) body += '<p class="doc-meta" style="margin-top:14px;word-break:break-all">링크: ' + esc(work.link) + '</p>';
    if (!body) body = '<div class="doc-body">아직 내용이 비어 있어요.</div>';
    return docShell(work, body);
  }
  function safeFileName(s) {
    return String(s || '').replace(/[\\/:*?"<>|]/g, '').replace(/\s+/g, '-').slice(0, 60) || '작품';
  }
  function downloadWorkHtml(sub) {
    var name = '스마트한-중학생활_' + safeFileName(sub.nickname) + '_' + safeFileName(sub.title) + '.html';
    downloadFile(name, buildStandaloneHtml(sub), 'text/html;charset=utf-8');
    toast('HTML 파일을 내려받았어요');
  }
  function previewModal(sub) {
    var html = buildStandaloneHtml(sub);
    var linkBtn = sub.link ? '<a class="btn btn-ghost" href="' + esc(sub.link) + '" target="_blank" rel="noopener">링크 열기 ' + ICON.ext + '</a>' : '';
    openModal({
      title: sub.title,
      sub: (sub.nickname || '') + ' · ' + stepNoLabel(sub.step) + ' · ' + typeLabel(sub.type) + (sub.seed ? ' · 시범 예시' : ''),
      wide: true,
      body: '<div class="preview-frame"><iframe class="preview-iframe" sandbox="allow-scripts" referrerpolicy="no-referrer" title="작품 미리보기"></iframe></div>',
      footer: '<button class="btn btn-ghost" type="button" data-act="close">닫기</button>' + linkBtn +
              '<button class="btn btn-primary" type="button" data-act="dl">' + ICON.download + ' HTML 다운로드</button>',
      onMount: function (el, close) {
        el.querySelector('.preview-iframe').srcdoc = html;
        el.querySelector('[data-act="close"]').addEventListener('click', close);
        el.querySelector('[data-act="dl"]').addEventListener('click', function () { downloadWorkHtml(sub); });
      }
    });
  }

  /* ── CSV ── */
  function csvCell(v) {
    return '"' + String(v == null ? '' : v).replace(/"/g, '""').replace(/\r?\n/g, ' ') + '"';
  }
  function exportCsv(subs) {
    var rows = [['번호', '제목', '닉네임', '유형', '단계', '제출 시각', '공개 상태', '시범 예시', '링크', '내용']];
    subs.forEach(function (s, i) {
      var content = (s.content || '').replace(/\r?\n/g, ' / ');
      rows.push([
        i + 1, s.title, s.nickname, typeLabel(s.type), stepNoLabel(s.step), fmtDate(s.createdAt),
        s.approved ? '공개 승인' : '승인 대기', s.seed ? '시범 예시' : '', s.link || '', content
      ]);
    });
    var csv = '\uFEFF' + rows.map(function (r) { return r.map(csvCell).join(','); }).join('\r\n');
    var d = new Date();
    var stamp = d.getFullYear() + pad2(d.getMonth() + 1) + pad2(d.getDate());
    downloadFile('스마트한-중학생활-제출목록-' + stamp + '.csv', csv, 'text/csv;charset=utf-8');
    toast('제출 목록 CSV를 내려받았어요');
  }

  /* ── 복사 버튼에 한 번에 연결 ── */
  function bindCopyButtons(root, resolver) {
    var btns = root.querySelectorAll('.copy-btn[data-copy-idx]');
    for (var i = 0; i < btns.length; i++) {
      (function (btn) {
        btn.addEventListener('click', function () {
          var text = resolver(btn.getAttribute('data-copy-idx'), btn);
          if (!text) return;
          copyText(text).then(function () {
            btn.classList.add('copied');
            btn.innerHTML = ICON.check + ' 복사됨';
            toast('질문을 복사했어요. [대괄호] 부분만 내 것으로 바꿔요.');
            setTimeout(function () { btn.classList.remove('copied'); btn.innerHTML = ICON.copy + ' 복사'; }, 1800);
          }).catch(function () { toast('복사가 안 됐어요. 글을 길게 눌러 직접 복사해 주세요.'); });
        });
      })(btns[i]);
    }
  }

  global.SMS = {
    KEYS: KEYS,
    getSettings: getSettings, setSettings: setSettings,
    getSubs: getSubs, saveSubs: saveSubs, addSub: addSub, updateSub: updateSub, removeSub: removeSub,
    getProgress: getProgress, saveProgress: saveProgress,
    esc: esc, fmtDate: fmtDate, uid: uid, pad2: pad2,
    stepById: stepById, stepNo: stepNo, stepNoLabel: stepNoLabel, weekById: weekById,
    typeLabel: typeLabel, typeLong: typeLong, hashStep: hashStep, goStep: goStep,
    copyText: copyText, toast: toast,
    openModal: openModal, closeModal: closeModal, confirmDialog: confirmDialog,
    studentUrl: studentUrl, openQrModal: openQrModal,
    downloadFile: downloadFile, buildStandaloneHtml: buildStandaloneHtml,
    downloadWorkHtml: downloadWorkHtml, previewModal: previewModal, exportCsv: exportCsv,
    bindCopyButtons: bindCopyButtons, ICON: ICON
  };
})(window);
