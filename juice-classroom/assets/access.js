/* 더콘텐츠스쿨 · 주스 이미지 연출 10가지 — 수강생 입장 코드
   ID 는 소문자로 바꿔 비교하고, PIN 과 함께 해시값으로만 보관합니다. */
(function () {
  var KEY = 'dcz-juice-classroom';
  var HASH = 'f798ec6a0bb2792b7b2953a336f4062c1024abbfcf0f8898c5465621b0eb0df4';
  var form = document.getElementById('access');
  if (!form) return;
  var error = document.getElementById('error');
  var button = form.querySelector('.submit');
  var label = button.innerHTML;

  function digest(text) {
    var data = new TextEncoder().encode(text);
    return crypto.subtle.digest('SHA-256', data).then(function (buffer) {
      return Array.prototype.map.call(new Uint8Array(buffer), function (b) {
        return ('0' + b.toString(16)).slice(-2);
      }).join('');
    });
  }

  function reset() {
    button.disabled = false;
    button.innerHTML = label;
  }

  form.addEventListener('submit', function (event) {
    event.preventDefault();
    var id = (form.elements.login.value || '').trim().toLowerCase();
    if (id.normalize) id = id.normalize('NFC');
    var pin = (form.elements.secret.value || '').trim();
    if (!id || !/^[0-9]+$/.test(pin)) {
      error.hidden = false;
      return;
    }
    button.disabled = true;
    button.textContent = '자료 여는 중…';
    digest(id + '|' + pin).then(function (value) {
      if (value === HASH) {
        try { sessionStorage.setItem(KEY, '1'); } catch (e) {}
        location.href = 'classroom.html';
        return;
      }
      reset();
      error.hidden = false;
      form.elements.secret.value = '';
      form.elements.secret.focus();
    });
  });

  window.addEventListener('pageshow', function () {
    if (button.disabled) reset();
  });
})();
