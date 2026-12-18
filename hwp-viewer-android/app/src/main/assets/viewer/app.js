/* 광고 없는 한글 뷰어 — 앱 스크립트
   .hwpx / .hwp 문서를 이 화면 안에서만 읽어 보여 줍니다. */
(function () {
  'use strict';

  var $ = function (id) { return document.getElementById(id); };
  var els = {
    body: document.body,
    screenHome: $('screenHome'),
    screenViewer: $('screenViewer'),
    fileInput: $('fileInput'),
    btnPick: $('btnPick'),
    dropzone: $('dropzone'),
    btnBack: $('btnBack'),
    btnOther: $('btnOther'),
    btnRetry: $('btnRetry'),
    fileName: $('fileName'),
    hwpNote: $('hwpNote'),
    loading: $('loading'),
    docBody: $('docBody'),
    errorBox: $('errorBox'),
    errorMsg: $('errorMsg'),
    afterDoc: $('afterDoc'),
    btnCopy: $('btnCopy'),
    segButtons: Array.prototype.slice.call(document.querySelectorAll('.seg button')),
    toast: $('toast'),
    installCard: $('installCard'),
    btnInstall: $('btnInstall')
  };

  var state = {
    screen: 'home',
    fileName: '',
    docText: '',
    size: 'md',
    busy: false
  };
  var SIZE_KEY = 'hwpviewer-size-v1';
  var MAX_BYTES = 60 * 1024 * 1024;
  var MAX_XML_CHARS = 30000000;

  /* ───────────────────────── 유틸 ───────────────────────── */

  function showScreen(name) {
    state.screen = name;
    els.screenHome.classList.toggle('on', name === 'home');
    els.screenViewer.classList.toggle('on', name === 'viewer');
    els.body.classList.toggle('viewing', name === 'viewer');
    if (name === 'viewer') window.scrollTo(0, 0);
  }

  var toastTimer = null;
  function toast(msg) {
    els.toast.textContent = msg;
    els.toast.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { els.toast.classList.remove('show'); }, 2200);
  }

  function ln(node) {
    return String(node.localName || node.nodeName || '').split(':').pop();
  }
  function directChildren(el, name) {
    var out = [];
    if (!el || !el.children) return out;
    for (var i = 0; i < el.children.length; i++) {
      if (ln(el.children[i]) === name) out.push(el.children[i]);
    }
    return out;
  }
  function u16(b, o) { return (b[o] | (b[o + 1] << 8)) & 0xffff; }
  function u32(b, o) { return ((b[o] | (b[o + 1] << 8) | (b[o + 2] << 16) | (b[o + 3] << 24)) >>> 0); }

  function cleanText(s) {
    return String(s)
      .replace(/\uF0FC/g, '\u2714')
      .replace(/[\uE000-\uF8FF]/g, '\u25A1')
      .replace(/\r\n?/g, '\n')
      .replace(/\u00A0/g, ' ')
      .replace(/[ \t]+$/gm, '')
      .replace(/\n{3,}/g, '\n\n')
      .replace(/^\n+|\n+$/g, '');
  }
  function isBlank(s) { return !s || !/\S/.test(s.replace(/\u200b/g, '')); }

  /* ───────────────────────── 표 배치(공통) ───────────────────────── */

  function layoutCells(cells, rowHint, colHint) {
    var occupied = {};
    function key(r, c) { return r + ',' + c; }
    function blocked(r, c, rs, cs) {
      for (var dr = 0; dr < rs; dr++) {
        for (var dc = 0; dc < cs; dc++) {
          if (occupied[key(r + dr, c + dc)]) return true;
        }
      }
      return false;
    }
    var maxR = Math.max((rowHint || 1) - 1, 0);
    var maxC = Math.max((colHint || 1) - 1, 0);
    var placed = [];
    for (var i = 0; i < cells.length; i++) {
      var cell = cells[i];
      var rs = Math.max(1, Math.min(cell.rowSpan || 1, 300));
      var cs = Math.max(1, Math.min(cell.colSpan || 1, 120));
      var r = Math.max(0, cell.row | 0);
      var c = Math.max(0, cell.col | 0);
      if (blocked(r, c, rs, cs)) {
        var found = false;
        var limit = Math.max(colHint || 0, c) + 100;
        for (var rr = r; rr < r + 600 && !found; rr++) {
          for (var cc = (rr === r ? c + 1 : 0); cc <= limit; cc++) {
            if (!blocked(rr, cc, rs, cs)) { r = rr; c = cc; found = true; break; }
          }
        }
      }
      for (var dr = 0; dr < rs; dr++) {
        for (var dc = 0; dc < cs; dc++) occupied[key(r + dr, c + dc)] = true;
      }
      if (r + rs - 1 > maxR) maxR = r + rs - 1;
      if (c + cs - 1 > maxC) maxC = c + cs - 1;
      placed.push({ row: r, col: c, rowSpan: rs, colSpan: cs, blocks: cell.blocks || [] });
    }
    var rows = [];
    for (var ri = 0; ri <= maxR; ri++) {
      var row = [];
      for (var pi = 0; pi < placed.length; pi++) {
        if (placed[pi].row === ri) row.push(placed[pi]);
      }
      row.sort(function (a, b) { return a.col - b.col; });
      rows.push(row);
    }
    return { type: 'tbl', rows: rows, cols: maxC + 1 };
  }

  /* ───────────────────────── .hwpx 읽기 ───────────────────────── */

  function parseHwpx(buffer) {
    if (typeof JSZip === 'undefined') return Promise.reject(new Error('LIB'));
    return JSZip.loadAsync(buffer).then(function (zip) {
      var names = Object.keys(zip.files).filter(function (n) {
        return /^Contents\/section\d*\.xml$/i.test(n);
      }).sort(function (a, b) {
        var na = parseInt((a.match(/(\d+)\.xml$/i) || [0, 0])[1], 10) || 0;
        var nb = parseInt((b.match(/(\d+)\.xml$/i) || [0, 0])[1], 10) || 0;
        return na - nb;
      });
      if (!names.length) throw new Error('BAD_ZIP');

      var chain = Promise.resolve();
      var allBlocks = [];
      names.forEach(function (name) {
        chain = chain.then(function () {
          return zip.files[name].async('string');
        }).then(function (xml) {
          if (xml.length > MAX_XML_CHARS) throw new Error('TOO_BIG');
          var doc = new DOMParser().parseFromString(xml, 'application/xml');
          if (doc.getElementsByTagName('parsererror').length) throw new Error('BAD_XML');
          var root = doc.documentElement;
          var kids = root ? Array.prototype.slice.call(root.children) : [];
          for (var i = 0; i < kids.length; i++) {
            var n = ln(kids[i]);
            if (n === 'p') {
              allBlocks = allBlocks.concat(hwpxParagraph(kids[i]));
            } else if (n === 'tbl') {
              allBlocks.push(hwpxTable(kids[i]));
            }
          }
        });
      });
      return chain.then(function () { return allBlocks; });
    });
  }

  function hwpxParagraph(p) {
    var out = [];
    var text = '';
    function flush() {
      var t = cleanText(text);
      if (!isBlank(t)) out.push({ type: 'p', text: t });
      text = '';
    }
    (function walk(node) {
      var kids = node.children || [];
      for (var i = 0; i < kids.length; i++) {
        var ch = kids[i];
        var n = ln(ch);
        if (n === 't') {
          text += ch.textContent || '';
        } else if (n === 'tab') {
          text += '\t';
        } else if (n === 'lineBreak' || n === 'br') {
          text += '\n';
        } else if (n === 'tbl') {
          flush();
          out.push(hwpxTable(ch));
        } else if (n === 'linesegarray' || n === 'lineseg' || n === 'p' || n === 'secPr' || n === 'colPr' || n === 'ctrl') {
          /* 줄 정보·문단 설정은 화면에 그리지 않습니다 */
        } else {
          walk(ch);
        }
      }
    })(p);
    flush();
    return out;
  }

  function hwpxTable(tbl) {
    var trs = directChildren(tbl, 'tr');
    var cells = [];
    for (var ri = 0; ri < trs.length; ri++) {
      var tcs = directChildren(trs[ri], 'tc');
      var seqCol = 0;
      for (var ci = 0; ci < tcs.length; ci++) {
        var tc = tcs[ci];
        var addr = directChildren(tc, 'cellAddr')[0];
        var span = directChildren(tc, 'cellSpan')[0];
        var row = addr ? (parseInt(addr.getAttribute('rowAddr') || '0', 10) || 0) : ri;
        var col = addr ? (parseInt(addr.getAttribute('colAddr') || '0', 10) || 0) : seqCol;
        var colSpan = span ? (parseInt(span.getAttribute('colSpan') || '1', 10) || 1) : 1;
        var rowSpan = span ? (parseInt(span.getAttribute('rowSpan') || '1', 10) || 1) : 1;
        seqCol = col + Math.max(1, colSpan);

        var blocks = [];
        var subs = directChildren(tc, 'subList');
        var hosts = subs.length ? subs : [tc];
        for (var hi = 0; hi < hosts.length; hi++) {
          var ps = directChildren(hosts[hi], 'p');
          for (var pi = 0; pi < ps.length; pi++) {
            blocks = blocks.concat(hwpxParagraph(ps[pi]));
          }
        }
        /* subList 바깥에 바로 붙은 문단이 있는 경우도 챙깁니다 */
        if (subs.length) {
          var loose = directChildren(tc, 'p');
          for (var li = 0; li < loose.length; li++) blocks = blocks.concat(hwpxParagraph(loose[li]));
        }
        cells.push({ row: row, col: col, rowSpan: rowSpan, colSpan: colSpan, blocks: blocks });
      }
    }
    return layoutCells(cells, trs.length, 0);
  }

  /* ───────────────────────── .hwp 읽기 ───────────────────────── */

  var TAG = { PARA_HEADER: 0x42, PARA_TEXT: 0x43, CTRL_HEADER: 0x47, LIST_HEADER: 0x48, TABLE: 0x4d };

  function cfbGet(cfb, path) {
    try {
      if (typeof CFB.find === 'function') {
        var f = CFB.find(cfb, path);
        if (f && f.content) return f.content;
      }
    } catch (e) { /* 아래에서 직접 찾습니다 */ }
    var target = path.toLowerCase();
    var paths = cfb.FullPaths || [];
    for (var i = 0; i < paths.length; i++) {
      var p = String(paths[i] || '').replace(/^\/+/, '').replace(/^Root Entry\//i, '');
      if (p.toLowerCase() === target) {
        var entry = cfb.FileIndex[i];
        if (entry && entry.content) return entry.content;
      }
    }
    return null;
  }

  function isTableCtrl(data, rec) {
    if (rec.size < 4) return false;
    var s = rec.start;
    return data[s] === 0x20 && data[s + 1] === 0x6c && data[s + 2] === 0x62 && data[s + 3] === 0x74; /* 'tbl ' */
  }

  function decodeHwpText(b) {
    var out = '';
    var j = 0;
    while (j + 1 < b.length) {
      var c = b[j] | (b[j + 1] << 8);
      j += 2;
      if (c === 9) { j += 14; out += '\t'; }
      else if ((c >= 1 && c <= 8) || c === 11 || c === 12 || (c >= 14 && c <= 23)) { j += 14; }
      else if (c === 10 || c === 13) { out += '\n'; }
      else if (c === 0) { out += ' '; }
      else { out += String.fromCharCode(c); }
    }
    return out;
  }

  function parseHwpRecords(data) {
    var recs = [];
    var len = data.length;
    var i = 0;
    while (i + 4 <= len) {
      var h = u32(data, i); i += 4;
      var tag = h & 0x3ff;
      var level = (h >>> 10) & 0x3ff;
      var size = (h >>> 20) & 0xfff;
      if (size === 0xfff) {
        if (i + 4 > len) break;
        size = u32(data, i); i += 4;
      }
      if (i + size > len) size = len - i;
      recs.push({ tag: tag, level: level, start: i, size: size });
      i += size;
    }
    return recs;
  }

  function buildHwpBlocks(recs, data) {
    var pos = 0;

    function parseParaList(level) {
      var blocks = [];
      while (pos < recs.length) {
        var r = recs[pos];
        if (r.level < level) break;
        if (r.level === level && r.tag === TAG.LIST_HEADER) break;
        if (r.level === level && r.tag === TAG.PARA_HEADER) {
          var text = '';
          pos++;
          while (pos < recs.length && recs[pos].level > level) {
            var r2 = recs[pos];
            if (r2.level === level + 1 && r2.tag === TAG.PARA_TEXT) {
              text += decodeHwpText(data.subarray(r2.start, r2.start + r2.size));
              pos++;
            } else if (r2.level === level + 1 && r2.tag === TAG.CTRL_HEADER && isTableCtrl(data, r2)) {
              pos++;
              blocks.push(parseTable(level + 1));
            } else {
              pos++;
            }
          }
          var t = cleanText(text);
          if (!isBlank(t)) blocks.push({ type: 'p', text: t });
          continue;
        }
        pos++;
      }
      return blocks;
    }

    function parseTable(ctrlLevel) {
      var rows = 0, cols = 0;
      if (pos < recs.length && recs[pos].tag === TAG.TABLE && recs[pos].level === ctrlLevel + 1) {
        var tr = recs[pos];
        if (tr.size >= 8) {
          rows = u16(data, tr.start + 4);
          cols = u16(data, tr.start + 6);
        }
        pos++;
      }
      var cells = [];
      while (pos < recs.length && recs[pos].level > ctrlLevel) {
        var r = recs[pos];
        if (r.level === ctrlLevel + 1 && r.tag === TAG.LIST_HEADER) {
          var b = data.subarray(r.start, r.start + r.size);
          var col = 0, row = 0, colSpan = 1, rowSpan = 1;
          if (b.length >= 16) {
            col = u16(b, 8);
            row = u16(b, 10);
            colSpan = u16(b, 12) || 1;
            rowSpan = u16(b, 14) || 1;
          }
          pos++;
          var cellBlocks = parseParaList(ctrlLevel + 1);
          cells.push({ row: row, col: col, rowSpan: rowSpan, colSpan: colSpan, blocks: cellBlocks });
          continue;
        }
        pos++;
      }
      return layoutCells(cells, rows, cols);
    }

    return parseParaList(0);
  }

  function parseHwp(buffer) {
    if (typeof CFB === 'undefined' || typeof pako === 'undefined') throw new Error('LIB');
    var u8 = new Uint8Array(buffer);
    var cfb;
    try {
      cfb = CFB.read(u8, { type: 'array' });
    } catch (e) {
      throw new Error('BAD_FILE');
    }
    var header = cfbGet(cfb, 'FileHeader');
    if (!header || header.length < 40) throw new Error('BAD_FILE');
    /* "HWP Document File" 서명 확인 */
    var sig = '';
    for (var k = 0; k < 20 && k < header.length; k++) sig += String.fromCharCode(header[k]);
    if (sig.indexOf('HWP Document File') !== 0) throw new Error('UNSUPPORTED');

    var props = u32(header, 36);
    var compressed = !!(props & 1);

    var paths = cfb.FullPaths || [];
    var secs = [];
    for (var i = 0; i < paths.length; i++) {
      var p = String(paths[i] || '').replace(/^\/+/, '').replace(/^Root Entry\//i, '');
      var m = p.match(/^BodyText\/Section(\d+)$/i);
      if (m) secs.push({ index: parseInt(m[1], 10), path: p });
    }
    secs.sort(function (a, b) { return a.index - b.index; });
    if (!secs.length) throw new Error('BAD_FILE');

    var blocks = [];
    for (var s = 0; s < secs.length; s++) {
      var raw = cfbGet(cfb, secs[s].path);
      if (!raw || !raw.length) continue;
      var data = raw;
      if (compressed) {
        try {
          data = pako.inflateRaw(raw);
        } catch (e1) {
          try { data = pako.inflate(raw); } catch (e2) { throw new Error('BAD_FILE'); }
        }
      }
      var recs = parseHwpRecords(data);
      blocks = blocks.concat(buildHwpBlocks(recs, data));
    }
    return blocks;
  }

  /* ───────────────────────── 화면 그리기 ───────────────────────── */

  function renderBlocks(container, blocks) {
    for (var i = 0; i < blocks.length; i++) {
      var b = blocks[i];
      if (b.type === 'p') {
        var p = document.createElement('p');
        p.className = 'doc-p';
        p.textContent = b.text;
        container.appendChild(p);
      } else if (b.type === 'tbl') {
        container.appendChild(renderTable(b));
      }
    }
  }

  function renderTable(tbl) {
    var wrap = document.createElement('div');
    wrap.className = 'tbl-wrap';

    var hint = document.createElement('div');
    hint.className = 'tbl-hint';
    hint.textContent = '표는 옆으로 넘겨서 볼 수 있어요';
    hint.hidden = true;

    var scroll = document.createElement('div');
    scroll.className = 'tbl-scroll';

    var table = document.createElement('table');
    table.className = 'doc-tbl';
    var colsMax = tbl.cols || 0;
    for (var cr = 0; cr < tbl.rows.length; cr++) {
      var sum = 0;
      for (var cc = 0; cc < tbl.rows[cr].length; cc++) sum += (tbl.rows[cr][cc].colSpan || 1);
      if (sum > colsMax) colsMax = sum;
    }
    var minPx = Math.min(860, colsMax * 116);
    if (colsMax > 3 && minPx > 340) table.style.minWidth = 'max(100%, ' + minPx + 'px)';
    var tbody = document.createElement('tbody');

    for (var r = 0; r < tbl.rows.length; r++) {
      var rowCells = tbl.rows[r];
      if (!rowCells.length) continue;
      var tr = document.createElement('tr');
      for (var c = 0; c < rowCells.length; c++) {
        var cell = rowCells[c];
        var td = document.createElement('td');
        if (cell.colSpan > 1) td.colSpan = cell.colSpan;
        if (cell.rowSpan > 1) td.rowSpan = cell.rowSpan;
        if (cell.blocks && cell.blocks.length) renderBlocks(td, cell.blocks);
        tr.appendChild(td);
      }
      tbody.appendChild(tr);
    }
    table.appendChild(tbody);
    scroll.appendChild(table);
    wrap.appendChild(hint);
    wrap.appendChild(scroll);
    return wrap;
  }

  function markScrollableTables() {
    var wraps = els.docBody.querySelectorAll('.tbl-wrap');
    for (var i = 0; i < wraps.length; i++) {
      var wrap = wraps[i];
      var scroll = wrap.querySelector('.tbl-scroll');
      var hint = wrap.querySelector('.tbl-hint');
      if (!scroll || !hint) continue;
      hint.hidden = !(scroll.scrollWidth > scroll.clientWidth + 4);
    }
  }

  function blocksToText(blocks) {
    var parts = [];
    for (var i = 0; i < blocks.length; i++) {
      var b = blocks[i];
      if (b.type === 'p') {
        parts.push(b.text);
      } else if (b.type === 'tbl') {
        for (var r = 0; r < b.rows.length; r++) {
          var cellsText = [];
          for (var c = 0; c < b.rows[r].length; c++) {
            cellsText.push(blocksToText(b.rows[r][c].blocks || []).replace(/\s*\n\s*/g, ' ').trim());
          }
          parts.push(cellsText.join('\t'));
        }
      }
    }
    return parts.join('\n');
  }

  function setLoadingView() {
    els.loading.hidden = false;
    els.docBody.hidden = true;
    els.errorBox.hidden = true;
    els.afterDoc.hidden = true;
    els.hwpNote.hidden = true;
    els.docBody.textContent = '';
  }

  function showError(err) {
    var code = (err && err.message) || '';
    var msg = '파일이 손상됐거나 열 수 없는 형식일 수 있어요. 한글에서 다시 저장한 파일인지 확인해 주세요.';
    if (code === 'UNSUPPORTED') msg = '한글 문서(.hwp · .hwpx)만 열 수 있어요. 다른 형식의 파일이면 한글에서 저장한 뒤 다시 골라 주세요.';
    else if (code === 'TOO_BIG') msg = '파일이 너무 커서 열기 어려워요. 60MB 이하의 문서를 골라 주세요.';
    else if (code === 'EMPTY_FILE') msg = '파일이 비어 있어요. 내용이 들어 있는 문서인지 확인해 주세요.';
    else if (code === 'BAD_ZIP' || code === 'BAD_XML' || code === 'BAD_FILE') msg = '파일이 손상됐거나 암호가 걸려 있을 수 있어요. 한글에서 다시 저장해 보세요.';
    else if (code === 'LIB') msg = '앱을 불러오지 못했어요. 인터넷 연결을 확인한 뒤 화면을 새로 열어 주세요.';
    els.errorMsg.textContent = msg;
    els.loading.hidden = true;
    els.docBody.hidden = true;
    els.errorBox.hidden = false;
    els.afterDoc.hidden = true;
    els.btnCopy.disabled = true;
  }

  function renderDoc(blocks, kind) {
    if (!blocks || !blocks.length) {
      showError(new Error('EMPTY_DOC'));
      els.errorMsg.textContent = '문서에서 읽을 글자를 찾지 못했어요. 빈 문서이거나 그림만 들어 있을 수 있어요.';
      return;
    }
    els.docBody.textContent = '';
    renderBlocks(els.docBody, blocks);
    els.docBody.className = 'doc-body sz-' + state.size;
    els.loading.hidden = true;
    els.errorBox.hidden = true;
    els.docBody.hidden = false;
    els.afterDoc.hidden = false;
    els.hwpNote.hidden = kind !== 'hwp';
    els.btnCopy.disabled = false;
    state.docText = blocksToText(blocks);
    markScrollableTables();
  }

  /* ───────────────────────── 파일 열기 ───────────────────────── */

  function readFileBuffer(file) {
    if (file && typeof file.arrayBuffer === 'function') return file.arrayBuffer();
    return new Promise(function (resolve, reject) {
      try {
        var fr = new FileReader();
        fr.onload = function () { resolve(fr.result); };
        fr.onerror = function () { reject(new Error('BAD_FILE')); };
        fr.readAsArrayBuffer(file);
      } catch (e) { reject(new Error('BAD_FILE')); }
    });
  }

  function openFile(file) {
    if (!file) return;
    if (state.busy) return;

    state.fileName = file.name || '문서';
    els.fileName.textContent = state.fileName;
    els.fileName.title = state.fileName;
    els.btnCopy.disabled = true;
    state.docText = '';
    showScreen('viewer');
    setLoadingView();

    if (file.size > MAX_BYTES) { showError(new Error('TOO_BIG')); return; }
    if (file.size === 0) { showError(new Error('EMPTY_FILE')); return; }

    state.busy = true;
    readFileBuffer(file).then(function (buf) {
      var head = new Uint8Array(buf, 0, Math.min(8, buf.byteLength));
      var isZip = head[0] === 0x50 && head[1] === 0x4B;
      var isOle = head[0] === 0xD0 && head[1] === 0xCF && head[2] === 0x11 && head[3] === 0xE0;
      var name = String(file.name || '').toLowerCase();
      return Promise.resolve().then(function () {
        if (isZip) return { blocks: parseHwpx(buf), kind: 'hwpx' };
        if (isOle) return { blocks: parseHwp(buf), kind: 'hwp' };
        if (/\.hwpx$/.test(name) && typeof JSZip !== 'undefined') return { blocks: parseHwpx(buf), kind: 'hwpx' };
        if (/\.hwp$/.test(name)) return { blocks: parseHwp(buf), kind: 'hwp' };
        throw new Error('UNSUPPORTED');
      }).then(function (res) {
        return Promise.resolve(res.blocks).then(function (blocks) {
          renderDoc(blocks, res.kind);
        });
      });
    }).catch(function (err) {
      if (window.console && console.error) console.error(err);
      showError(err);
    }).then(function () {
      state.busy = false;
    });
  }

  function pickFile() {
    els.fileInput.value = '';
    els.fileInput.click();
  }

  function goHome() {
    showScreen('home');
    els.fileInput.value = '';
    window.scrollTo(0, 0);
  }

  /* ───────────────────────── 이벤트 ───────────────────────── */

  els.btnPick.addEventListener('click', pickFile);
  els.fileInput.addEventListener('change', function () {
    var f = els.fileInput.files && els.fileInput.files[0];
    if (f) openFile(f);
  });
  els.btnBack.addEventListener('click', goHome);
  els.btnOther.addEventListener('click', pickFile);
  els.btnRetry.addEventListener('click', pickFile);

  /* 끌어다 놓기 */
  ['dragenter', 'dragover'].forEach(function (evt) {
    document.addEventListener(evt, function (e) {
      e.preventDefault();
      if (state.screen === 'home') els.dropzone.classList.add('over');
    });
  });
  document.addEventListener('dragleave', function (e) {
    if (e.target === document.documentElement || e.target === document.body) els.dropzone.classList.remove('over');
  });
  document.addEventListener('drop', function (e) {
    e.preventDefault();
    els.dropzone.classList.remove('over');
    var files = e.dataTransfer && e.dataTransfer.files;
    if (files && files.length) openFile(files[0]);
  });

  /* 글자 크기 */
  function applySize(size, save) {
    if (size !== 'sm' && size !== 'md' && size !== 'lg') size = 'md';
    state.size = size;
    els.docBody.className = 'doc-body sz-' + size;
    els.segButtons.forEach(function (b) {
      var on = b.getAttribute('data-size') === size;
      b.classList.toggle('on', on);
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
    markScrollableTables();
    if (save) { try { localStorage.setItem(SIZE_KEY, size); } catch (e) { /* 저장 못 해도 괜찮아요 */ } }
  }
  els.segButtons.forEach(function (b) {
    b.addEventListener('click', function () { applySize(b.getAttribute('data-size'), true); });
  });
  try {
    var savedSize = localStorage.getItem(SIZE_KEY);
    if (savedSize) applySize(savedSize, false);
  } catch (e) { /* 기본 크기로 */ }

  /* 본문 복사 */
  function legacyCopy(text) {
    var ta = document.createElement('textarea');
    ta.value = text;
    ta.setAttribute('readonly', '');
    ta.style.position = 'fixed';
    ta.style.top = '-1000px';
    ta.style.opacity = '0';
    document.body.appendChild(ta);
    ta.select();
    var ok = false;
    try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
    document.body.removeChild(ta);
    return ok;
  }
  els.btnCopy.addEventListener('click', function () {
    if (!state.docText) return;
    var text = state.docText;
    /* 앱(안드로이드 WebView)에서는 네이티브 클립보드로 복사합니다 */
    try {
      if (window.AndroidBridge && typeof window.AndroidBridge.copyText === 'function') {
        if (window.AndroidBridge.copyText(text)) { toast('본문을 모두 복사했어요'); return; }
      }
    } catch (e) { /* 아래 브라우저 방식으로 이어서 시도 */ }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(function () {
        toast('본문을 모두 복사했어요');
      }).catch(function () {
        if (legacyCopy(text)) toast('본문을 모두 복사했어요');
        else toast('복사하지 못했어요. 아래 본문을 길게 눌러 복사해 주세요');
      });
    } else if (legacyCopy(text)) {
      toast('본문을 모두 복사했어요');
    } else {
      toast('복사하지 못했어요. 아래 본문을 길게 눌러 복사해 주세요');
    }
  });

  window.addEventListener('resize', function () {
    if (state.screen === 'viewer') markScrollableTables();
  });

  /* ───────────────────────── 홈 화면에 추가 ───────────────────────── */
  var deferredPrompt = null;
  var standalone = false;
  try {
    standalone = (window.matchMedia && window.matchMedia('(display-mode: standalone)').matches) || window.navigator.standalone === true;
  } catch (e) { standalone = false; }
  if (standalone) {
    els.installCard.hidden = true;
  }
  window.addEventListener('beforeinstallprompt', function (e) {
    e.preventDefault();
    deferredPrompt = e;
    els.btnInstall.hidden = false;
  });
  els.btnInstall.addEventListener('click', function () {
    if (!deferredPrompt) return;
    deferredPrompt.prompt();
    deferredPrompt.userChoice.catch(function () {}).then(function () {
      deferredPrompt = null;
      els.btnInstall.hidden = true;
    });
  });
  window.addEventListener('appinstalled', function () {
    els.btnInstall.hidden = true;
    toast('홈 화면에 추가했어요');
  });

  /* ───────────────────────── 앱처럼 쓰기(오프라인 준비) ───────────────────────── */
  if ('serviceWorker' in navigator && !window.AndroidBridge) {
    window.addEventListener('load', function () {
      navigator.serviceWorker.register('./sw.js').catch(function () { /* 인터넷 없이도 그대로 쓸 수 있어요 */ });
    });
  }

  /* ───────────────────────── 안드로이드 앱(WebView) 연결 ───────────────────────── */

  function blobFromBytes(bytes, fileName) {
    var blob = new Blob([bytes], { type: 'application/octet-stream' });
    try {
      Object.defineProperty(blob, 'name', { value: fileName || '문서', configurable: true });
    } catch (e) { /* 이름을 못 붙여도 내용은 열립니다 */ }
    return blob;
  }

  function base64ToBytes(b64) {
    var bin = atob(String(b64 || ''));
    var len = bin.length;
    var bytes = new Uint8Array(len);
    for (var i = 0; i < len; i++) bytes[i] = bin.charCodeAt(i);
    return bytes;
  }

  function openBytes(bytes, fileName) {
    if (!bytes || !bytes.length) {
      showScreen('viewer');
      showError(new Error('EMPTY_FILE'));
      return false;
    }
    openFile(blobFromBytes(bytes, fileName));
    return true;
  }

  /* 앱이 파일 바이트를 base64 문자열로 넘겨줄 때: window.openHwpFromBase64('문서.hwp', '0M8R...') */
  window.openHwpFromBase64 = function (fileName, base64) {
    try {
      return openBytes(base64ToBytes(base64), fileName);
    } catch (e) {
      showScreen('viewer');
      showError(new Error('BAD_FILE'));
      return false;
    }
  };

  /* 앱이 큰 파일을 조각내어 넘겨줄 때: __hwpOnChunk(순번, base64) 여러 번 → __hwpOnFile(이름, 조각 수) */
  var incomingChunks = [];
  window.__hwpOnChunk = function (index, base64) {
    if (index === 0) incomingChunks = [];
    incomingChunks[index] = base64;
    return true;
  };
  window.__hwpOnFile = function (fileName, total) {
    var parts = incomingChunks;
    incomingChunks = [];
    try {
      var decoded = [];
      var size = 0;
      for (var i = 0; i < total; i++) {
        if (typeof parts[i] !== 'string') throw new Error('BAD_FILE');
        var chunk = base64ToBytes(parts[i]);
        decoded.push(chunk);
        size += chunk.length;
      }
      var bytes = new Uint8Array(size);
      var offset = 0;
      for (var j = 0; j < decoded.length; j++) {
        bytes.set(decoded[j], offset);
        offset += decoded[j].length;
      }
      return openBytes(bytes, fileName);
    } catch (e) {
      showScreen('viewer');
      showError(new Error('BAD_FILE'));
      return false;
    }
  };

  /* 앱의 뒤로 가기 버튼: 문서 보기 화면이면 첫 화면으로 돌아갑니다 */
  window.__hwpBack = function () {
    if (state.screen === 'viewer') { goHome(); return true; }
    return false;
  };

  /* 앱(WebView) 안에서 실행 중이면 앱에 준비됐다고 알리고, 홈 화면 추가 안내는 숨깁니다 */
  try {
    if (window.AndroidBridge) {
      if (els.installCard) els.installCard.hidden = true;
      if (typeof window.AndroidBridge.onReady === 'function') window.AndroidBridge.onReady();
    }
  } catch (e) { /* 웹 브라우저에서는 그냥 지나갑니다 */ }
})();
