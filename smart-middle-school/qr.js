/* 오프라인 QR 코드 만들기 — 바이트 모드 · 오류 보정 M · 버전 1~10 (외부 인터넷 불필요) */
(function (global) {
  'use strict';

  var ECC_PER_BLOCK = [-1, 10, 16, 26, 18, 24, 16, 18, 22, 22, 26];
  var NUM_BLOCKS    = [-1, 1, 1, 1, 2, 2, 4, 4, 4, 5, 5];

  function gfMul(x, y) {
    var z = 0;
    for (var i = 7; i >= 0; i--) {
      z = (z << 1) ^ ((z >>> 7) * 0x11D);
      z ^= ((y >>> i) & 1) * x;
    }
    return z & 0xFF;
  }

  function rsDivisor(degree) {
    var r = [], i;
    for (i = 0; i < degree; i++) r.push(0);
    r[degree - 1] = 1;
    var root = 1;
    for (var k = 0; k < degree; k++) {
      for (var j = 0; j < degree; j++) {
        r[j] = gfMul(r[j], root);
        if (j + 1 < degree) r[j] ^= r[j + 1];
      }
      root = gfMul(root, 0x02);
    }
    return r;
  }

  function rsRemainder(data, divisor) {
    var res = [], i, j;
    for (i = 0; i < divisor.length; i++) res.push(0);
    for (i = 0; i < data.length; i++) {
      var factor = data[i] ^ res.shift();
      res.push(0);
      for (j = 0; j < divisor.length; j++) res[j] ^= gfMul(divisor[j], factor);
    }
    return res;
  }

  function rawModules(ver) {
    var result = (16 * ver + 128) * ver + 64;
    if (ver >= 2) {
      var numAlign = Math.floor(ver / 7) + 2;
      result -= (25 * numAlign - 10) * numAlign - 55;
      if (ver >= 7) result -= 36;
    }
    return result;
  }

  function dataCodewords(ver) {
    return Math.floor(rawModules(ver) / 8) - ECC_PER_BLOCK[ver] * NUM_BLOCKS[ver];
  }

  function utf8Bytes(str) {
    var out = [];
    for (var i = 0; i < str.length; i++) {
      var c = str.charCodeAt(i);
      if (c < 0x80) out.push(c);
      else if (c < 0x800) out.push(0xC0 | (c >> 6), 0x80 | (c & 63));
      else if (c >= 0xD800 && c <= 0xDBFF && i + 1 < str.length) {
        var c2 = str.charCodeAt(i + 1);
        var cp = 0x10000 + ((c - 0xD800) << 10) + (c2 - 0xDC00);
        i++;
        out.push(0xF0 | (cp >> 18), 0x80 | ((cp >> 12) & 63), 0x80 | ((cp >> 6) & 63), 0x80 | (cp & 63));
      } else out.push(0xE0 | (c >> 12), 0x80 | ((c >> 6) & 63), 0x80 | (c & 63));
    }
    return out;
  }

  function alignmentPositions(ver) {
    if (ver === 1) return [];
    var numAlign = Math.floor(ver / 7) + 2;
    var step = Math.ceil((ver * 4 + 4) / (numAlign * 2 - 2)) * 2;
    var result = [6];
    for (var pos = ver * 4 + 10; result.length < numAlign; pos -= step) result.splice(1, 0, pos);
    return result;
  }

  function maskBit(mask, x, y) {
    switch (mask) {
      case 0: return (x + y) % 2 === 0;
      case 1: return y % 2 === 0;
      case 2: return x % 3 === 0;
      case 3: return (x + y) % 3 === 0;
      case 4: return (Math.floor(x / 3) + Math.floor(y / 2)) % 2 === 0;
      case 5: return (x * y) % 2 + (x * y) % 3 === 0;
      case 6: return ((x * y) % 2 + (x * y) % 3) % 2 === 0;
      default: return ((x + y) % 2 + (x * y) % 3) % 2 === 0;
    }
  }

  function encodeData(text) {
    var bytes = utf8Bytes(text);
    var ver = 0, v;
    for (v = 1; v <= 10; v++) {
      var cap = dataCodewords(v) * 8;
      var need = 4 + (v <= 9 ? 8 : 16) + bytes.length * 8;
      if (need <= cap) { ver = v; break; }
    }
    if (!ver) throw new Error('QR 글자가 너무 깁니다');

    var bits = [];
    function push(val, len) { for (var b = len - 1; b >= 0; b--) bits.push((val >>> b) & 1); }
    push(4, 4);
    push(bytes.length, ver <= 9 ? 8 : 16);
    var i;
    for (i = 0; i < bytes.length; i++) push(bytes[i], 8);
    var capBits = dataCodewords(ver) * 8;
    for (i = 0; i < 4 && bits.length < capBits; i++) bits.push(0);
    while (bits.length % 8 !== 0) bits.push(0);
    var data = [];
    for (i = 0; i < bits.length; i += 8) {
      var byteVal = 0;
      for (var q = 0; q < 8; q++) byteVal = (byteVal << 1) | bits[i + q];
      data.push(byteVal);
    }
    var pad = 0xEC;
    while (data.length < dataCodewords(ver)) { data.push(pad); pad = pad === 0xEC ? 0x11 : 0xEC; }

    /* 블록 나누기 → 오류 보정 코드 붙이기 → 차례대로 섞기 */
    var numBlocks = NUM_BLOCKS[ver];
    var eccLen = ECC_PER_BLOCK[ver];
    var rawCw = Math.floor(rawModules(ver) / 8);
    var numShort = numBlocks - (rawCw % numBlocks);
    var shortLen = Math.floor(rawCw / numBlocks);
    var div = rsDivisor(eccLen);
    var blocks = [];
    var k = 0;
    for (i = 0; i < numBlocks; i++) {
      var len = shortLen - eccLen + (i < numShort ? 0 : 1);
      var dat = data.slice(k, k + len);
      k += len;
      var ecc = rsRemainder(dat, div);
      if (i < numShort) dat.push(0);
      blocks.push(dat.concat(ecc));
    }
    var result = [];
    for (i = 0; i < blocks[0].length; i++) {
      for (var j = 0; j < blocks.length; j++) {
        if (i !== shortLen - eccLen || j >= numShort) result.push(blocks[j][i]);
      }
    }
    return { ver: ver, cw: result };
  }

  function buildMatrix(ver, cw, forcedMask) {
    var size = ver * 4 + 17;
    var mods = [], isFn = [], y, x, i;
    for (y = 0; y < size; y++) {
      mods.push([]); isFn.push([]);
      for (x = 0; x < size; x++) { mods[y].push(false); isFn[y].push(false); }
    }
    function setFn(xx, yy, dark) {
      if (xx < 0 || yy < 0 || xx >= size || yy >= size) return;
      mods[yy][xx] = dark; isFn[yy][xx] = true;
    }
    function drawFormat(mask) {
      var dataF = (0 << 3) | mask; /* 오류 보정 M = 0 */
      var rem = dataF, r;
      for (r = 0; r < 10; r++) rem = (rem << 1) ^ ((rem >>> 9) * 0x537);
      var bitsF = ((dataF << 10) | rem) ^ 0x5412;
      for (i = 0; i <= 5; i++) setFn(8, i, ((bitsF >>> i) & 1) !== 0);
      setFn(8, 7, ((bitsF >>> 6) & 1) !== 0);
      setFn(8, 8, ((bitsF >>> 7) & 1) !== 0);
      setFn(7, 8, ((bitsF >>> 8) & 1) !== 0);
      for (i = 9; i < 15; i++) setFn(14 - i, 8, ((bitsF >>> i) & 1) !== 0);
      for (i = 0; i < 8; i++) setFn(size - 1 - i, 8, ((bitsF >>> i) & 1) !== 0);
      for (i = 8; i < 15; i++) setFn(8, size - 15 + i, ((bitsF >>> i) & 1) !== 0);
      setFn(8, size - 8, true);
    }

    /* 시간 표시줄 */
    for (i = 0; i < size; i++) { setFn(6, i, i % 2 === 0); setFn(i, 6, i % 2 === 0); }
    /* 찾기 위치 3곳 */
    function finder(cx, cy) {
      for (var dy = -4; dy <= 4; dy++) for (var dx = -4; dx <= 4; dx++) {
        var d = Math.max(Math.abs(dx), Math.abs(dy));
        setFn(cx + dx, cy + dy, d !== 2 && d !== 4);
      }
    }
    finder(3, 3); finder(size - 4, 3); finder(3, size - 4);
    /* 정렬 위치 */
    var ap = alignmentPositions(ver);
    for (i = 0; i < ap.length; i++) for (var j = 0; j < ap.length; j++) {
      if ((i === 0 && j === 0) || (i === 0 && j === ap.length - 1) || (i === ap.length - 1 && j === 0)) continue;
      for (var dy2 = -2; dy2 <= 2; dy2++) for (var dx2 = -2; dx2 <= 2; dx2++) {
        setFn(ap[i] + dx2, ap[j] + dy2, Math.max(Math.abs(dx2), Math.abs(dy2)) !== 1);
      }
    }
    drawFormat(0);
    if (ver >= 7) {
      var rem = ver;
      for (i = 0; i < 12; i++) rem = (rem << 1) ^ ((rem >>> 11) * 0x1F25);
      var bitsV = (ver << 12) | rem;
      for (i = 0; i < 18; i++) {
        var darkV = ((bitsV >>> i) & 1) !== 0;
        var a = size - 11 + (i % 3), b = Math.floor(i / 3);
        setFn(a, b, darkV); setFn(b, a, darkV);
      }
    }

    /* 내용 비트 채우기 */
    var idx = 0;
    var total = cw.length * 8;
    for (var right = size - 1; right >= 1; right -= 2) {
      if (right === 6) right = 5;
      for (var vert = 0; vert < size; vert++) {
        for (var jj = 0; jj < 2; jj++) {
          var xx = right - jj;
          var upward = ((right + 1) & 2) === 0;
          var yy = upward ? size - 1 - vert : vert;
          if (!isFn[yy][xx] && idx < total) {
            mods[yy][xx] = ((cw[idx >>> 3] >>> (7 - (idx & 7))) & 1) !== 0;
            idx++;
          }
        }
      }
    }

    function maskedVal(mask, px, py) {
      return isFn[py][px] ? mods[py][px] : (mods[py][px] !== maskBit(mask, px, py));
    }

    function penaltyFor(mask) {
      var score = 0, px, py, run, prev, dark = 0, dir;
      for (py = 0; py < size; py++) {
        for (dir = 0; dir < 2; dir++) {
          run = 0; prev = null;
          for (px = 0; px < size; px++) {
            var val = dir === 0 ? maskedVal(mask, px, py) : maskedVal(mask, py, px);
            if (dir === 0 && val) dark++;
            if (val === prev) run++;
            else { if (run >= 5) score += 3 + (run - 5); prev = val; run = 1; }
          }
          if (run >= 5) score += 3 + (run - 5);
        }
      }
      for (py = 0; py < size - 1; py++) for (px = 0; px < size - 1; px++) {
        var v0 = maskedVal(mask, px, py);
        if (v0 === maskedVal(mask, px + 1, py) && v0 === maskedVal(mask, px, py + 1) && v0 === maskedVal(mask, px + 1, py + 1)) score += 3;
      }
      var P1 = [1, 0, 1, 1, 1, 0, 1, 0, 0, 0, 0], P2 = [0, 0, 0, 0, 1, 0, 1, 1, 1, 0, 1];
      for (py = 0; py < size; py++) {
        for (px = 0; px <= size - 11; px++) {
          var ok1 = true, ok2 = true, ok3 = true, ok4 = true;
          for (var kk2 = 0; kk2 < 11; kk2++) {
            var va = maskedVal(mask, px + kk2, py) ? 1 : 0;
            var vb = maskedVal(mask, py, px + kk2) ? 1 : 0;
            if (va !== P1[kk2]) ok1 = false;
            if (va !== P2[kk2]) ok2 = false;
            if (vb !== P1[kk2]) ok3 = false;
            if (vb !== P2[kk2]) ok4 = false;
          }
          if (ok1) score += 40;
          if (ok2) score += 40;
          if (ok3) score += 40;
          if (ok4) score += 40;
        }
      }
      var totalM = size * size;
      var kBal = Math.floor(Math.abs(dark * 20 - totalM * 10) / totalM);
      score += kBal * 10;
      return score;
    }

    var bestMask, bestScore = Infinity, m;
    if (typeof forcedMask === 'number') {
      bestMask = forcedMask;
    } else {
      for (m = 0; m < 8; m++) {
        var sc = penaltyFor(m);
        if (sc < bestScore) { bestScore = sc; bestMask = m; }
      }
    }
    for (y = 0; y < size; y++) for (x = 0; x < size; x++) {
      if (!isFn[y][x] && maskBit(bestMask, x, y)) mods[y][x] = !mods[y][x];
    }
    drawFormat(bestMask);
    return { size: size, modules: mods, mask: bestMask, version: ver };
  }

  function QRCodeMatrix(text, maskOverride) {
    var enc = encodeData(text);
    return buildMatrix(enc.ver, enc.cw, maskOverride);
  }

  function QRCodeSvg(text, px) {
    var r = QRCodeMatrix(text);
    var size = r.size, q = 4, n = size + q * 2;
    var d = '';
    for (var y = 0; y < size; y++) for (var x = 0; x < size; x++) {
      if (r.modules[y][x]) d += 'M' + (x + q) + ' ' + (y + q) + 'h1v1h-1z';
    }
    var w = px || 260;
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' + n + ' ' + n + '" width="' + w + '" height="' + w + '" shape-rendering="crispEdges" role="img" aria-label="학생 접속 QR 코드">' +
      '<rect width="' + n + '" height="' + n + '" fill="#FFFFFF"/><path d="' + d + '" fill="#0F172A"/></svg>';
  }

  global.SMSQR = { matrix: QRCodeMatrix, svg: QRCodeSvg };
})(window);
