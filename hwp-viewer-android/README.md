# 광고 없는 한글 뷰어 — 안드로이드 앱 (hwp-viewer-android)

`../hwp-viewer/` 웹앱을 안드로이드 WebView 껍데기로 감싼 설치용 앱(.apk)입니다.
폰에서 `.hwp` · `.hwpx` 파일을 다운받아 누르면 "연결 프로그램" 목록에 **한글 뷰어**가 뜨고, 고르면 바로 열립니다.

- 앱 이름: `한글 뷰어` / 패키지: `com.thecontentschool.hwpviewer`
- `minSdk 24` (Android 7.0+) / `targetSdk 34` / `compileSdk 34` / Java 17 · Gradle 8.7 · AGP 8.5.2
- **인터넷 권한 없음** — 화면(assets/viewer)과 문서를 모두 폰 안에서만 읽습니다. 광고·추적 없음.
- 서명 키는 저장소에 없습니다. (아래 "서명 키" 참고)

## 받는 곳

- **GitHub Release**: <https://github.com/moonflowergarden123-arch/lecture-board/releases/tag/v1.0.2> → `hwp-viewer-v1.0.2.apk` 내려받기 (GitHub 가 Release 자산 이름에서 한글을 `_` 로 바꿔서 영문 이름으로 올렸습니다. 받은 뒤 원하는 이름으로 바꿔도 그대로 설치됩니다)
- 빌드 결과물 사본: 워크스페이스 `downloads/광고없는_한글뷰어_v1.0.2.apk` (0.55MB, sha256 `8da606fe62df59b8db5ddbac471f033daf41739870d40cf3b13a9e67c977dc8a`, Release 자산과 같은 파일)
- v1.0.0·v1.0.1에서 설치한 폰은 같은 서명 키로 서명한 v1.0.2를 덮어쓰기 업데이트할 수 있습니다. (이전 파일 `downloads/광고없는_한글뷰어.apk`·`downloads/광고없는_한글뷰어_v1.0.1.apk` 와 `releases/tag/v1.0.0`·`releases/tag/v1.0.1` 도 그대로 남아 있음)
- **v1.0.2 변경 사항**: 내장 웹 폰트(woff2 5종, 약 0.8MB)와 `@font-face` 를 완전히 빼고 기기의 기본 글꼴로 문서를 보여 줍니다. 오프라인 캐시 이름을 `hwp-viewer-v3` 로 올려 예전 폰트 캐시도 버립니다. APK 크기 1,309,695 → 546,562 bytes.
- 자동 빌드가 켜지면: 저장소 **Actions → Build HWP Viewer APK → 최신 실행 → Artifacts → `hwp-viewer-apk`**

## 설치

1. 폰에서 위 링크를 열어 `광고없는_한글뷰어_v1.0.2.apk` 를 내려받습니다.
2. 내려받은 파일을 누르면 "출처를 알 수 없는 앱 설치 허용"을 한 번 묻습니다 → 허용 → 설치.
3. 파일 관리자·브라우저·카톡·메일에서 `.hwp`/`.hwpx` 파일을 누르면 연결 프로그램에 **한글 뷰어**가 나옵니다. ("항상 이 앱으로"를 고르면 다음부터 바로 열립니다)

## 구조

```
hwp-viewer-android/
├─ app/
│  ├─ build.gradle                       (compileSdk 34 · minSdk 24 · targetSdk 34 · Java 17)
│  └─ src/main/
│     ├─ AndroidManifest.xml             VIEW/SEND intent-filter 등록 (인터넷 권한 없음)
│     ├─ java/com/thecontentschool/hwpviewer/MainActivity.java
│     ├─ assets/viewer/                  hwp-viewer 웹앱 복사본 (index.html·app.css·app.js·vendor·icons)
│     └─ res/                            아이콘(mipmap, adaptive icon)·문자열·테마
├─ build.gradle · settings.gradle · gradle.properties · gradlew(8.7 wrapper)
├─ github-actions/build-hwp-viewer-apk.yml   GitHub Actions 워크플로 (아래 설명대로 .github/workflows/ 로 옮겨 켭니다)
└─ README.md
```

## 동작 메모

- **화면 로드**: `WebViewAssetLoader` 로 `https://appassets.androidplatform.net/assets/viewer/index.html` (앱 내부 assets, 로컬).
- **파일 열기(밖에서)**: `ACTION_VIEW`(content·file, 한글 MIME·`.hwp/.hwpx` pathPattern(host=`*`)·content/file `*/*` 일반 필터) / `ACTION_SEND` → `ContentResolver` 로 바이트를 읽어 192KB씩 base64 조각으로 `evaluateJavascript` 전달 → `window.__hwpOnChunk(i, b64)` → `window.__hwpOnFile(name, total)` → `openFile()`. 60MB 초과는 안내 토스트. `onNewIntent` 처리(앱이 떠 있는 상태에서 다른 파일을 누르면 그 문서로 교체). 작은 파일용 한 번짜리 함수 `window.openHwpFromBase64(name, b64)` 도 있습니다.
- **앱 안의 "문서 열기"**: `WebChromeClient.onShowFileChooser` → `ACTION_GET_CONTENT` `*/*` 선택기(형식은 파일 첫 바이트 서명으로 판별).
- **본문 복사**: `@JavascriptInterface AndroidBridge.copyText(text)` → 안드로이드 클립보드(웹뷰에서도 100%).
- **뒤로 가기**: 문서 보기 화면이면 첫 화면으로, 첫 화면이면 앱 닫기(`window.__hwpBack`).
- **웹앱과의 관계**: `../hwp-viewer/app.js` 에 추가한 `window.openHwpFromBase64` · `window.__hwpOnChunk` · `window.__hwpOnFile` · `window.__hwpBack` 과 `AndroidBridge` 분기는 브라우저에서는 아무 일도 하지 않아 웹앱 동작이 그대로입니다. `app/src/main/assets/viewer/` 는 그 복사본입니다.

## GitHub Actions 자동 빌드 켜기

이 저장소에 연결된 GitHub 앱(Pickle)에는 `workflows` 권한이 없어서 `.github/workflows/build-hwp-viewer-apk.yml` 을 직접 커밋할 수 없었습니다.
그래서 워크플로 파일을 `github-actions/build-hwp-viewer-apk.yml` 에 두었습니다. 다음 중 하나로 켜면 됩니다.

- GitHub 웹에서 **Add file → Create new file** → 파일 이름 `.github/workflows/build-hwp-viewer-apk.yml` → `github-actions/build-hwp-viewer-apk.yml` 내용을 붙여넣고 커밋
- 또는 GitHub 앱 연결 설정에서 Workflows 권한을 허용한 뒤, 이 파일을 `.github/workflows/` 로 옮겨 커밋

워크플로 내용: JDK 17(Temurin) · Android SDK platform 34 / build-tools 34.0.0 · Gradle 8.7(wrapper) · `assembleRelease` → `hwp-viewer-apk` 아티팩트 업로드.
`main` 에 `hwp-viewer-android/**` 변경을 푸시하거나 Actions 탭에서 수동 실행(workflow_dispatch)하면 돌아갑니다.

## 서명 키

- 빌드 서명 키: PKCS12(`storeType PKCS12`, alias `hwpviewer`), 인증서 `CN=HWP Viewer, O=TheContentSchool, C=KR`, SHA-256 `7A:59:C4:BD:FA:17:83:68:F9:03:0D:34:ED:52:69:F1:EC:74:0F:6F:0A:FF:F2:4A:E1:C7:81:E7:34:4F:36:C1`.
- 저장소 밖 워크스페이스 `hwp-viewer-android-keystore/` 에 보관(`keystore.p12`, `password.txt`). 저장소에는 절대 넣지 않습니다(`.gitignore` 에 `*.p12`·`.signing/`).
- 워크플로는 저장소 secrets `HWPVIEWER_KEYSTORE_BASE64`(keystore base64)·`HWPVIEWER_KEYSTORE_PASSWORD` 가 있으면 그것으로 서명하고, 없으면 처음 만든 키를 Actions 캐시(`hwpviewer-signing-keystore-v1`)에 보관해 같은 서명으로 이어 빌드합니다.
- 같은 키로 서명해야 새 버전을 덮어 설치(업데이트)할 수 있습니다.

## 로컬 빌드 (선택)

```bash
# JDK 17, Android SDK(platform 34, build-tools 34.0.0)
cd hwp-viewer-android
HWPVIEWER_KEYSTORE_FILE=/path/keystore.p12 \
HWPVIEWER_KEYSTORE_PASSWORD=... HWPVIEWER_KEY_ALIAS=hwpviewer \
./gradlew assembleRelease
# → app/build/outputs/apk/release/app-release.apk
```
