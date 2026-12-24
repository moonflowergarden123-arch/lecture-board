/* ============================================================
   Christmas card PNG exporter (1080 x 1920, pure Canvas 2D)
   Shared by xmas-card/ and thecontentsschool/
   window.XmasCardPng.save({ card, imgSrc, fileName, toast })
   window.XmasCardPng.render(card, imgElem) -> canvas (for checks)
============================================================ */
(function (global) {
  'use strict';

  var W = 1080, H = 1920;

  var FONT_KO = '"Paperlogy","Pretendard Variable",Pretendard,-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Malgun Gothic","Noto Sans KR","Nanum Gothic",sans-serif';
  var FONT_EN = '"Cormorant Garamond","Playfair Display",Georgia,"Times New Roman",serif';
  var FONT_SCRIPT = '"Great Vibes","Brush Script MT","Snell Roundhand","Segoe Script",cursive';

  /* ------------------------------------------------------------
     Utils
  ------------------------------------------------------------ */
  function loadImage(src) {
    return new Promise(function (resolve, reject) {
      var im = new Image();
      im.onload = function () { resolve(im); };
      im.onerror = function () { reject(new Error('image load failed')); };
      im.src = src;
    });
  }

  function waitFonts() {
    if (!document.fonts || !document.fonts.load) return Promise.resolve();
    var wanted = [
      '400 48px Paperlogy', '500 48px Paperlogy', '600 48px Paperlogy', '700 48px Paperlogy',
      'italic 600 48px "Cormorant Garamond"', '700 48px "Cormorant Garamond"',
      '400 112px "Great Vibes"'
    ];
    var jobs = [];
    for (var i = 0; i < wanted.length; i++) {
      (function (f) {
        try { jobs.push(document.fonts.load(f, '메리 크리스마스 Merry Christmas To. From. 2027')); }
        catch (e) { jobs.push(Promise.resolve()); }
      })(wanted[i]);
    }
    try { jobs.push(document.fonts.ready); } catch (e) {}
    return Promise.race([
      Promise.all(jobs),
      new Promise(function (r) { setTimeout(r, 3200); })
    ]).then(function () {
      // give the browser one paint frame so fresh faces are usable on canvas
      return new Promise(function (r) { setTimeout(r, 30); });
    });
  }

  function mulberry32(a) {
    return function () {
      a |= 0; a = a + 0x6D2B79F5 | 0;
      var t = Math.imul(a ^ a >>> 15, 1 | a);
      t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
      return ((t ^ t >>> 14) >>> 0) / 4294967296;
    };
  }

  function roundRectPath(ctx, x, y, w, h, r) {
    var rr = Math.min(r, w / 2, h / 2);
    ctx.beginPath();
    ctx.moveTo(x + rr, y);
    ctx.arcTo(x + w, y, x + w, y + h, rr);
    ctx.arcTo(x + w, y + h, x, y + h, rr);
    ctx.arcTo(x, y + h, x, y, rr);
    ctx.arcTo(x, y, x + w, y, rr);
    ctx.closePath();
  }

  /* keep-all wrap: break at spaces first, by character only if a single word is too wide */
  function wrapLines(ctx, text, maxWidth) {
    var out = [];
    var src = String(text == null ? '' : text).replace(/\r\n/g, '\n').replace(/\r/g, '\n');
    var paras = src.split('\n');
    for (var p = 0; p < paras.length; p++) {
      var para = paras[p];
      if (para.replace(/\s/g, '') === '') { out.push(''); continue; }
      var tokens = para.split(' ');
      var line = '';
      for (var i = 0; i < tokens.length; i++) {
        var tok = tokens[i];
        if (tok === '') { continue; }
        var cand = line ? line + ' ' + tok : tok;
        if (ctx.measureText(cand).width <= maxWidth) { line = cand; continue; }
        if (line) out.push(line);
        line = '';
        if (ctx.measureText(tok).width <= maxWidth) { line = tok; continue; }
        // break an over-long word by character
        var piece = '';
        for (var c = 0; c < tok.length; c++) {
          var ch = tok.charAt(c);
          if (piece && ctx.measureText(piece + ch).width > maxWidth) { out.push(piece); piece = ch; }
          else piece += ch;
        }
        line = piece;
      }
      out.push(line);
    }
    return out.length ? out : [''];
  }

  function spacedWidth(ctx, text, sp) {
    var w = 0;
    for (var i = 0; i < text.length; i++) {
      w += ctx.measureText(text.charAt(i)).width + (i < text.length - 1 ? sp : 0);
    }
    return w;
  }

  function drawSpaced(ctx, text, x, y, sp, align) {
    var total = spacedWidth(ctx, text, sp);
    var cx = align === 'center' ? x - total / 2 : x;
    ctx.textAlign = 'left';
    for (var i = 0; i < text.length; i++) {
      ctx.fillText(text.charAt(i), cx, y);
      cx += ctx.measureText(text.charAt(i)).width + sp;
    }
  }

  /* ------------------------------------------------------------
     Decorative shapes (static, PNG only)
  ------------------------------------------------------------ */
  function drawSparkle(ctx, x, y, r, alpha, color, rot) {
    ctx.save();
    ctx.translate(x, y);
    ctx.rotate(rot || 0);
    ctx.fillStyle = color || ('rgba(246,224,164,' + alpha + ')');
    ctx.beginPath();
    for (var i = 0; i < 8; i++) {
      var ang = (Math.PI / 4) * i;
      var rad = (i % 2 === 0) ? r : r * 0.2;
      var px = Math.cos(ang - Math.PI / 2) * rad, py = Math.sin(ang - Math.PI / 2) * rad;
      if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
    }
    ctx.closePath();
    ctx.fill();
    ctx.restore();
  }

  function drawFlake(ctx, x, y, r, alpha, rot, color) {
    ctx.save();
    ctx.translate(x, y);
    ctx.rotate(rot || 0);
    ctx.strokeStyle = color || ('rgba(255,255,255,' + alpha + ')');
    ctx.lineWidth = Math.max(1.4, r * 0.13);
    ctx.lineCap = 'round';
    for (var i = 0; i < 6; i++) {
      var a = (Math.PI / 3) * i;
      var ex = Math.cos(a) * r, ey = Math.sin(a) * r;
      ctx.beginPath();
      ctx.moveTo(0, 0); ctx.lineTo(ex, ey);
      ctx.stroke();
      var bx = Math.cos(a) * r * 0.6, by = Math.sin(a) * r * 0.6;
      var bl = r * 0.3;
      ctx.beginPath();
      ctx.moveTo(bx, by);
      ctx.lineTo(bx + Math.cos(a + Math.PI / 4.5) * bl, by + Math.sin(a + Math.PI / 4.5) * bl);
      ctx.moveTo(bx, by);
      ctx.lineTo(bx + Math.cos(a - Math.PI / 4.5) * bl, by + Math.sin(a - Math.PI / 4.5) * bl);
      ctx.stroke();
    }
    ctx.restore();
  }

  function drawSnow(ctx) {
    var rnd = mulberry32(20261225);
    // soft bokeh dots
    for (var i = 0; i < 54; i++) {
      var x = rnd() * W, y = rnd() * H * 0.95;
      var r = 2 + rnd() * 6;
      var a = 0.10 + rnd() * 0.34;
      var g = ctx.createRadialGradient(x, y, 0, x, y, r);
      g.addColorStop(0, 'rgba(255,255,255,' + a.toFixed(3) + ')');
      g.addColorStop(0.55, 'rgba(255,255,255,' + (a * 0.42).toFixed(3) + ')');
      g.addColorStop(1, 'rgba(255,255,255,0)');
      ctx.fillStyle = g;
      ctx.beginPath();
      ctx.arc(x, y, r, 0, Math.PI * 2);
      ctx.fill();
    }
    // a few crisp snowflakes near the edges
    var flakeSpots = [
      [112, 150, 24], [968, 118, 20], [92, 420, 14], [990, 520, 22],
      [120, 1680, 20], [956, 1756, 26], [72, 1120, 13], [1012, 1280, 15],
      [222, 70, 13], [858, 1862, 14], [44, 760, 12], [1044, 880, 12]
    ];
    for (var k = 0; k < flakeSpots.length; k++) {
      var s = flakeSpots[k];
      drawFlake(ctx, s[0], s[1], s[2], 0.14 + rnd() * 0.16, rnd() * Math.PI, 'rgba(255,255,255,' + (0.18 + rnd() * 0.22).toFixed(3) + ')');
    }
    // tiny gold sparkles
    var stars = [[170, 250], [930, 300], [130, 900], [975, 1010], [200, 1500], [900, 1590], [64, 580], [1030, 690]];
    for (var j = 0; j < stars.length; j++) {
      drawSparkle(ctx, stars[j][0], stars[j][1], 10 + rnd() * 12, 0, 'rgba(246,224,164,' + (0.2 + rnd() * 0.3).toFixed(3) + ')', rnd() * 0.6);
    }
  }

  /* ------------------------------------------------------------
     Layout measurement
  ------------------------------------------------------------ */
  var GEOM = {
    cardW: 912,
    padX: 68,
    padTop: 80,
    padBottom: 78,
    innerW: 912 - 68 * 2,
    maxCardH: 1696,
    minCardTop: 86
  };

  function layoutFor(ctx, card, fs, geom) {
    var innerW = geom.innerW;

    // 1. script header (auto-shrink to fit width)
    var hf = 112;
    ctx.font = '400 ' + hf + 'px ' + FONT_SCRIPT;
    var hw = ctx.measureText(card.header).width;
    if (hw > innerW && hw > 0) {
      hf = Math.max(56, Math.floor(hf * innerW / hw));
      ctx.font = '400 ' + hf + 'px ' + FONT_SCRIPT;
    }
    var headerH = Math.round(hf * 1.06);

    // 2. ornament row
    var ornTop = 2, ornH = 44, ornBottom = 26;

    // 3. To.
    var toFs = fs + 4;
    var toPreFs = Math.round(toFs * 0.96);
    ctx.font = 'italic 600 ' + toPreFs + 'px ' + FONT_EN;
    var toPreW = ctx.measureText('To.').width;
    var toGap = Math.round(toFs * 0.36);
    ctx.font = '600 ' + toFs + 'px ' + FONT_KO;
    var toLines = wrapLines(ctx, card.to, innerW - toPreW - toGap);
    var toLineH = Math.round(toFs * 1.52);
    var toH = toLines.length * toLineH;

    // 4. gold rule
    var ruleTop = 34, ruleH = 3, ruleBottom = 40;

    // 5. body
    ctx.font = '400 ' + fs + 'px ' + FONT_KO;
    var bodyLines = wrapLines(ctx, card.msg, innerW);
    var bodyLineH = Math.round(fs * 1.82);
    var bodyH = Math.max(bodyLines.length, 1) * bodyLineH;

    // 6. From.
    var fromMarginTop = 42;
    var fromFs = Math.round(fs * 0.84);
    var fromPreFs = Math.round(fromFs * 1.06);
    ctx.font = 'italic 600 ' + fromPreFs + 'px ' + FONT_EN;
    var fromPreW = ctx.measureText('From.').width;
    var fromGap = Math.round(fromFs * 0.34);
    ctx.font = '500 ' + fromFs + 'px ' + FONT_KO;
    var fromLines = wrapLines(ctx, card.from, innerW - fromPreW - fromGap);
    var fromLineH = Math.round(fromFs * 1.55);
    var fromH = fromLines.length * fromLineH;

    // 7. slogan badge
    var slogan = !!card.slogan;
    var slogFs = 36, slogSp = 6;
    ctx.font = '700 ' + slogFs + 'px ' + FONT_EN;
    var slogW = spacedWidth(ctx, card.sloganText, slogSp);
    var badgeW = Math.ceil(slogW) + 96;
    var badgeH = 84;
    var sloganMarginTop = 50;
    var sloganBlock = slogan ? (sloganMarginTop + badgeH) : 0;

    var totalH = geom.padTop + headerH + ornTop + ornH + ornBottom + toH +
      ruleTop + ruleH + ruleBottom + bodyH + fromMarginTop + fromH + sloganBlock + geom.padBottom;

    return {
      fs: fs, hf: hf, headerH: headerH,
      ornTop: ornTop, ornH: ornH, ornBottom: ornBottom,
      toFs: toFs, toPreFs: toPreFs, toPreW: toPreW, toGap: toGap, toLines: toLines, toLineH: toLineH, toH: toH,
      ruleTop: ruleTop, ruleH: ruleH, ruleBottom: ruleBottom,
      bodyLines: bodyLines, bodyLineH: bodyLineH, bodyH: bodyH,
      fromMarginTop: fromMarginTop, fromFs: fromFs, fromPreFs: fromPreFs, fromPreW: fromPreW, fromGap: fromGap,
      fromLines: fromLines, fromLineH: fromLineH, fromH: fromH,
      slogan: slogan, slogFs: slogFs, slogSp: slogSp, badgeW: badgeW, badgeH: badgeH, sloganMarginTop: sloganMarginTop,
      totalH: totalH
    };
  }

  function normalizeCard(raw) {
    var c = raw || {};
    return {
      bg: c.bg === 'tree' ? 'tree' : 'village',
      header: c.header || 'Merry Christmas',
      to: String(c.to == null ? '' : c.to),
      msg: String(c.msg == null ? '' : c.msg),
      from: String(c.from == null ? '' : c.from),
      slogan: !!c.slogan,
      sloganText: String(c.sloganText || 'JUST DO IT 2027').toUpperCase()
    };
  }

  /* ------------------------------------------------------------
     Canvas rendering
  ------------------------------------------------------------ */
  function render(cardRaw, bgImg) {
    var card = normalizeCard(cardRaw);
    var geom = GEOM;

    var cv = document.createElement('canvas');
    cv.width = W; cv.height = H;
    var ctx = cv.getContext('2d');

    // ---- background (object-fit: cover) ----
    var iw = bgImg.naturalWidth || bgImg.width || W;
    var ih = bgImg.naturalHeight || bgImg.height || H;
    var sc = Math.max(W / iw, H / ih);
    var dw = iw * sc, dh = ih * sc;
    ctx.fillStyle = '#050c1a';
    ctx.fillRect(0, 0, W, H);
    ctx.drawImage(bgImg, (W - dw) / 2, (H - dh) / 2, dw, dh);

    // ---- shade: dark gradient top/bottom + vignette ----
    var g1 = ctx.createLinearGradient(0, 0, 0, H);
    g1.addColorStop(0, 'rgba(4,9,20,.52)');
    g1.addColorStop(0.26, 'rgba(4,9,20,.26)');
    g1.addColorStop(0.6, 'rgba(4,9,20,.38)');
    g1.addColorStop(1, 'rgba(4,9,20,.80)');
    ctx.fillStyle = g1;
    ctx.fillRect(0, 0, W, H);
    var vg = ctx.createRadialGradient(W / 2, H / 2, H * 0.16, W / 2, H / 2, H * 0.72);
    vg.addColorStop(0, 'rgba(4,9,20,0)');
    vg.addColorStop(1, 'rgba(3,8,18,.58)');
    ctx.fillStyle = vg;
    ctx.fillRect(0, 0, W, H);

    // ---- static snow decoration ----
    drawSnow(ctx);

    // ---- choose body font size so the card fits ----
    var fsList = [48, 46, 44, 42, 40, 38, 36, 34, 32, 30, 28, 26, 24];
    var lay = null;
    for (var i = 0; i < fsList.length; i++) {
      lay = layoutFor(ctx, card, fsList[i], geom);
      if (lay.totalH <= geom.maxCardH) break;
    }

    // ---- glass card frame ----
    var cardX = Math.round((W - geom.cardW) / 2);
    var cardW = geom.cardW;
    var cardH = lay.totalH;
    var cardY = Math.round((H - cardH) / 2);
    if (cardY < geom.minCardTop) cardY = geom.minCardTop;
    var radius = 58;

    ctx.save();
    ctx.shadowColor = 'rgba(0,0,0,.55)';
    ctx.shadowBlur = 64;
    ctx.shadowOffsetY = 26;
    roundRectPath(ctx, cardX, cardY, cardW, cardH, radius);
    var cg = ctx.createLinearGradient(cardX, cardY, cardX + cardW * 0.35, cardY + cardH);
    if (card.bg === 'tree') {
      cg.addColorStop(0, 'rgba(12,45,38,.86)');
      cg.addColorStop(1, 'rgba(8,18,25,.93)');
    } else {
      cg.addColorStop(0, 'rgba(19,37,68,.85)');
      cg.addColorStop(1, 'rgba(7,15,31,.92)');
    }
    ctx.fillStyle = cg;
    ctx.fill();
    ctx.restore();

    // gold thin border + inner gloss
    ctx.save();
    roundRectPath(ctx, cardX + 1.5, cardY + 1.5, cardW - 3, cardH - 3, radius - 1.5);
    ctx.lineWidth = 3;
    ctx.strokeStyle = 'rgba(232,200,119,.58)';
    ctx.stroke();
    roundRectPath(ctx, cardX + 10, cardY + 10, cardW - 20, cardH - 20, radius - 10);
    ctx.lineWidth = 1.5;
    ctx.strokeStyle = 'rgba(255,255,255,.07)';
    ctx.stroke();
    ctx.restore();

    // corner sparkles (like the live letter card)
    drawSparkle(ctx, cardX + cardW - 56, cardY + 60, 15, 0, 'rgba(246,224,164,.9)', 0.2);
    drawSparkle(ctx, cardX + 58, cardY + cardH - 58, 13, 0, 'rgba(246,224,164,.8)', -0.3);

    // ---- content ----
    var left = cardX + geom.padX;
    var right = cardX + cardW - geom.padX;
    var centerX = W / 2;
    var y = cardY + geom.padTop;

    // header: Merry Christmas (gold gradient)
    ctx.save();
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.font = '400 ' + lay.hf + 'px ' + FONT_SCRIPT;
    var hg = ctx.createLinearGradient(centerX - 310, 0, centerX + 310, 0);
    hg.addColorStop(0, '#f9ecc4');
    hg.addColorStop(0.28, '#e8c877');
    hg.addColorStop(0.5, '#fff6dd');
    hg.addColorStop(0.72, '#e2b453');
    hg.addColorStop(1, '#f7e3a8');
    ctx.fillStyle = hg;
    ctx.shadowColor = 'rgba(232,200,119,.30)';
    ctx.shadowBlur = 26;
    ctx.fillText(card.header, centerX, y + lay.headerH / 2 + lay.hf * 0.02);
    ctx.restore();
    y += lay.headerH;

    // ornament: line — flake — line
    y += lay.ornTop;
    var oy = y + lay.ornH / 2;
    ctx.save();
    var lgL = ctx.createLinearGradient(centerX - 196, 0, centerX - 30, 0);
    lgL.addColorStop(0, 'rgba(232,200,119,0)');
    lgL.addColorStop(1, 'rgba(232,200,119,.62)');
    ctx.fillStyle = lgL;
    ctx.fillRect(centerX - 196, oy - 1, 166, 2);
    var lgR = ctx.createLinearGradient(centerX + 30, 0, centerX + 196, 0);
    lgR.addColorStop(0, 'rgba(232,200,119,.62)');
    lgR.addColorStop(1, 'rgba(232,200,119,0)');
    ctx.fillStyle = lgR;
    ctx.fillRect(centerX + 30, oy - 1, 166, 2);
    drawFlake(ctx, centerX, oy, 13, 0, 0, 'rgba(232,200,119,.9)');
    ctx.restore();
    y += lay.ornH + lay.ornBottom;

    // To.
    ctx.save();
    ctx.textBaseline = 'middle';
    ctx.textAlign = 'left';
    ctx.font = 'italic 600 ' + lay.toPreFs + 'px ' + FONT_EN;
    ctx.fillStyle = '#f6e0a4';
    ctx.fillText('To.', left, y + lay.toLineH / 2 + 2);
    ctx.font = '600 ' + lay.toFs + 'px ' + FONT_KO;
    ctx.fillStyle = '#fbf5e7';
    var toX = left + lay.toPreW + lay.toGap;
    for (var t = 0; t < lay.toLines.length; t++) {
      ctx.fillText(lay.toLines[t], toX, y + t * lay.toLineH + lay.toLineH / 2 + 2);
    }
    ctx.restore();
    y += lay.toH;

    // gold rule
    y += lay.ruleTop;
    var rg = ctx.createLinearGradient(left, 0, right, 0);
    rg.addColorStop(0, 'rgba(232,200,119,0)');
    rg.addColorStop(0.22, 'rgba(232,200,119,.55)');
    rg.addColorStop(0.5, 'rgba(246,224,164,.78)');
    rg.addColorStop(0.78, 'rgba(232,200,119,.55)');
    rg.addColorStop(1, 'rgba(232,200,119,0)');
    ctx.fillStyle = rg;
    ctx.fillRect(left, y, right - left, lay.ruleH);
    y += lay.ruleH + lay.ruleBottom;

    // body
    ctx.save();
    ctx.font = '400 ' + lay.fs + 'px ' + FONT_KO;
    ctx.fillStyle = '#f8f2e4';
    ctx.textAlign = 'left';
    ctx.textBaseline = 'middle';
    for (var b = 0; b < lay.bodyLines.length; b++) {
      if (lay.bodyLines[b]) ctx.fillText(lay.bodyLines[b], left, y + b * lay.bodyLineH + lay.bodyLineH / 2 + 2);
    }
    ctx.restore();
    y += lay.bodyH;

    // From.
    y += lay.fromMarginTop;
    ctx.save();
    ctx.textBaseline = 'middle';
    ctx.textAlign = 'right';
    ctx.font = '500 ' + lay.fromFs + 'px ' + FONT_KO;
    ctx.fillStyle = 'rgba(247,240,225,.92)';
    var fLastW = 0;
    for (var f = 0; f < lay.fromLines.length; f++) {
      var fl = lay.fromLines[f];
      if (f === lay.fromLines.length - 1) fLastW = ctx.measureText(fl).width;
      if (fl) ctx.fillText(fl, right, y + f * lay.fromLineH + lay.fromLineH / 2 + 2);
    }
    ctx.font = 'italic 600 ' + lay.fromPreFs + 'px ' + FONT_EN;
    ctx.fillStyle = '#f6e0a4';
    ctx.textAlign = 'left';
    ctx.fillText('From.', right - fLastW - lay.fromGap - lay.fromPreW,
      y + (lay.fromLines.length - 1) * lay.fromLineH + lay.fromLineH / 2 + 2);
    ctx.restore();
    y += lay.fromH;

    // slogan pill
    if (lay.slogan) {
      y += lay.sloganMarginTop;
      var bw = lay.badgeW, bh = lay.badgeH;
      var bx = centerX - bw / 2, by = y;
      ctx.save();
      ctx.shadowColor = 'rgba(227,185,93,.42)';
      ctx.shadowBlur = 30;
      ctx.shadowOffsetY = 10;
      var bg = ctx.createLinearGradient(bx, by, bx + bw, by + bh);
      bg.addColorStop(0, '#f8e7b5');
      bg.addColorStop(0.45, '#e2b960');
      bg.addColorStop(1, '#c9993c');
      roundRectPath(ctx, bx, by, bw, bh, bh / 2);
      ctx.fillStyle = bg;
      ctx.fill();
      ctx.restore();
      // top gloss
      ctx.save();
      roundRectPath(ctx, bx + 6, by + 4, bw - 12, bh / 2 - 4, bh / 4);
      ctx.fillStyle = 'rgba(255,255,255,.16)';
      ctx.fill();
      ctx.restore();
      ctx.save();
      ctx.font = '700 ' + lay.slogFs + 'px ' + FONT_EN;
      ctx.fillStyle = '#1b1408';
      ctx.textBaseline = 'middle';
      drawSpaced(ctx, card.sloganText, centerX, by + bh / 2 + 2, lay.slogSp, 'center');
      ctx.restore();
      y += bh;
    }

    cv.__layout = { cardY: cardY, cardH: cardH, fs: lay.fs, bodyLines: lay.bodyLines.length, bottom: y };
    return cv;
  }

  /* ------------------------------------------------------------
     Modal fallback (in-app browsers such as KakaoTalk)
  ------------------------------------------------------------ */
  var modalEl = null, modalImg = null, modalDl = null, modalShare = null, modalClose = null;
  var modalBlob = null, modalFile = null, modalName = 'christmas-card.png';

  var MODAL_CSS = '' +
    '.xpng-modal{position:fixed;inset:0;z-index:1400;display:flex;align-items:center;justify-content:center;padding:18px;background:rgba(2,6,14,.88);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);overflow-y:auto;-webkit-overflow-scrolling:touch}' +
    '.xpng-box{width:100%;max-width:400px;margin:auto;padding:18px 16px 16px;border-radius:24px;border:1px solid rgba(232,200,119,.45);background:linear-gradient(180deg,rgba(16,30,54,.98) 0%,rgba(6,13,26,.98) 100%);box-shadow:0 24px 70px rgba(0,0,0,.6);text-align:center}' +
    '.xpng-title{margin:0 0 6px;font-size:16px;font-weight:700;color:#fbecc4}' +
    '.xpng-desc{margin:0 0 12px;font-size:13px;line-height:1.55;color:rgba(247,240,225,.78);word-break:keep-all}' +
    '.xpng-desc b{color:#ffd9d0}' +
    '.xpng-img{display:block;width:auto;max-width:100%;max-height:56vh;max-height:56dvh;margin:0 auto;border-radius:16px;border:1px solid rgba(232,200,119,.4);box-shadow:0 16px 40px rgba(0,0,0,.55);-webkit-touch-callout:default;user-select:auto;-webkit-user-select:auto;pointer-events:auto}' +
    '.xpng-actions{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin:14px 0 0}' +
    '.xpng-btn{appearance:none;-webkit-appearance:none;display:inline-flex;align-items:center;justify-content:center;min-height:46px;padding:0 18px;border-radius:999px;font-family:inherit;font-size:14px;font-weight:700;line-height:1.2;text-decoration:none;cursor:pointer;border:1px solid rgba(232,200,119,.45);background:rgba(255,255,255,.06);color:#f3e7c9}' +
    '.xpng-btn-gold{color:#1b1408;border-color:transparent;background:linear-gradient(135deg,#f8e7b5 0%,#e2b960 45%,#c9993c 100%);box-shadow:0 7px 22px rgba(227,185,93,.36)}' +
    '.xpng-btn:active{transform:scale(.97)}';

  function hideModal() {
    if (!modalEl) return;
    modalEl.hidden = true;
    document.body.classList.remove('xpng-open');
  }

  function ensureModal() {
    if (modalEl) return;
    var st = document.createElement('style');
    st.id = 'xpng-style';
    st.textContent = MODAL_CSS;
    document.head.appendChild(st);

    modalEl = document.createElement('div');
    modalEl.className = 'xpng-modal';
    modalEl.id = 'xpngModal';
    modalEl.hidden = true;
    modalEl.setAttribute('role', 'dialog');
    modalEl.setAttribute('aria-modal', 'true');
    modalEl.setAttribute('aria-labelledby', 'xpngTitle');
    modalEl.innerHTML =
      '<div class="xpng-box">' +
        '<p class="xpng-title" id="xpngTitle">🖼️ 카드 이미지가 완성됐어요</p>' +
        '<p class="xpng-desc">아래 이미지를 <b>길게 눌러</b> ‘사진에 저장’을 눌러 주세요.</p>' +
        '<img class="xpng-img" id="xpngImg" alt="저장할 크리스마스 카드 이미지">' +
        '<div class="xpng-actions">' +
          '<button type="button" class="xpng-btn xpng-btn-gold" id="xpngShare" hidden>공유·저장</button>' +
          '<a class="xpng-btn xpng-btn-gold" id="xpngDl" download>다운로드</a>' +
          '<button type="button" class="xpng-btn" id="xpngClose">닫기</button>' +
        '</div>' +
      '</div>';
    document.body.appendChild(modalEl);

    modalImg = document.getElementById('xpngImg');
    modalDl = document.getElementById('xpngDl');
    modalShare = document.getElementById('xpngShare');
    modalClose = document.getElementById('xpngClose');

    modalClose.addEventListener('click', hideModal);
    modalEl.addEventListener('click', function (e) { if (e.target === modalEl) hideModal(); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && !modalEl.hidden) hideModal();
    });
    modalShare.addEventListener('click', function () {
      if (!modalFile || !navigator.share) return;
      try {
        navigator.share({ files: [modalFile], title: '크리스마스 카드' }).catch(function () {});
      } catch (e) {}
    });
  }

  function showModal(dataUrl, blob, fileName) {
    ensureModal();
    modalBlob = blob || null;
    modalName = fileName || 'christmas-card.png';
    modalFile = null;
    if (blob) {
      try { modalFile = new File([blob], modalName, { type: 'image/png' }); } catch (e) { modalFile = null; }
    }
    modalImg.src = dataUrl;
    modalDl.href = dataUrl;
    modalDl.setAttribute('download', modalName);
    var canShare = !!(modalFile && navigator.canShare && navigator.share);
    if (canShare) {
      try { canShare = navigator.canShare({ files: [modalFile] }); } catch (e2) { canShare = false; }
    }
    modalShare.hidden = !canShare;
    modalEl.hidden = false;
    document.body.classList.add('xpng-open');
    try { modalClose.focus({ preventScroll: true }); } catch (e) {}
  }

  /* ------------------------------------------------------------
     Download / save
  ------------------------------------------------------------ */
  function isInAppBrowser() {
    var ua = navigator.userAgent || '';
    return /KAKAOTALK|Instagram|FBAN|FBAV|Line\/|NAVER\(inapp|DaumApps|WhatsApp|everytime/i.test(ua);
  }

  function triggerDownload(url, fileName) {
    var a = document.createElement('a');
    a.href = url;
    a.download = fileName;
    a.rel = 'noopener';
    a.style.display = 'none';
    document.body.appendChild(a);
    try { a.click(); } catch (e) {}
    setTimeout(function () {
      try { a.parentNode && a.parentNode.removeChild(a); } catch (e) {}
    }, 4000);
  }

  function save(opts) {
    opts = opts || {};
    var card = normalizeCard(opts.card);
    var fileName = opts.fileName || 'christmas-card.png';
    return waitFonts()
      .then(function () { return loadImage(opts.imgSrc); })
      .then(function (img) {
        var cv = render(card, img);
        var dataUrl = cv.toDataURL('image/png');
        return new Promise(function (resolve) {
          if (cv.toBlob) {
            cv.toBlob(function (blob) { resolve({ blob: blob, dataUrl: dataUrl }); }, 'image/png');
          } else {
            resolve({ blob: null, dataUrl: dataUrl });
          }
        });
      })
      .then(function (r) {
        if (isInAppBrowser() || !r.blob) {
          showModal(r.dataUrl, r.blob, fileName);
          return 'modal';
        }
        var url = URL.createObjectURL(r.blob);
        triggerDownload(url, fileName);
        if (typeof opts.toast === 'function') opts.toast('PNG로 저장했어요!');
        setTimeout(function () { try { URL.revokeObjectURL(url); } catch (e) {} }, 6000);
        return 'download';
      });
  }

  global.XmasCardPng = {
    size: { width: W, height: H },
    render: render,
    save: save,
    hideModal: hideModal,
    isInAppBrowser: isInAppBrowser,
    _wrapLines: wrapLines
  };
})(window);
