# 🧃 1~2교시 프롬프트북 · 주스 버전 (더콘텐츠스쿨 | 오현주 강사)

수강생이 강의 중에 여는 웹교안입니다. 주스병 사진 한 장을 첨부하고, 01~09번 프롬프트 전문을
`프롬프트 복사` 버튼으로 복사해 chatgpt에 붙여넣는 방식으로 진행합니다.

- 라이브: https://moonflowergarden123-arch.github.io/lecture-board/juice-promptbook/
- 로그인: 수업에서 안내하는 아이디 / 숫자 PIN (아이디·PIN은 해시값으로만 들어 있어 소스에 그대로 보이지 않습니다)
- `로그아웃` 버튼으로 나가면 다음 사람이 다시 아이디를 입력해야 합니다.

## 구성

| 파일 | 역할 |
| --- | --- |
| `index.html` | 로그인 화면 + 프롬프트북 본문 (단일 파일, 01~09번 목차·복사·반응형 포함) |
| `assets/juice-bottle.jpg` | 로그인 화면 세로 사진 |
| `assets/juice-wide.jpg` | 로그인 화면 모바일(가로) 사진 |
| `build.py` | `work/juice/p1.txt`~`p9.txt` 원고로 `index.html`을 다시 만드는 빌드 스크립트 |

## 고칠 때

- 프롬프트 문구: `p1.txt`~`p9.txt`(원고) 수정 → `python3 build.py` → 커밋·푸시
- 목차 제목·아이콘: `build.py`의 `TITLES`, `SVGS` 수정
- 로그인 아이디/PIN: `python3 -c "import hashlib;print(hashlib.sha256(b'아이디|핀').hexdigest())"` 로 해시를 만들어 `build.py`의 `HASH` 값 교체 후 재빌드

## 참고

- 아이디/PIN은 브라우저 화면을 여는 사람을 가리는 수업용 잠금장치입니다(서버 인증 아님).
  링크를 아는 사람은 소스를 볼 수 있으니, 민감한 자료는 올리지 않습니다.
- 글꼴은 Pretendard(무료, SIL OFL) CDN을 사용합니다. 인터넷이 없으면 시스템 글꼴로 표시됩니다.
