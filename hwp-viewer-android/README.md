# 광고 없는 한글 뷰어 — 안드로이드 앱 (hwp-viewer-android)

`../hwp-viewer/` 웹앱을 안드로이드 WebView 껍데기로 감싼 설치용 앱(.apk)입니다.
폰에서 `.hwp` · `.hwpx` 파일을 다운받아 누르면 "연결 프로그램" 목록에 **한글 뷰어**가 뜨고, 고르면 바로 열립니다.

- 앱 이름: `한글 뷰어`
- 패키지: `com.thecontentschool.hwpviewer`
- `minSdk 24` (Android 7.0+) / `targetSdk 34` / `compileSdk 34`
- **인터넷 권한 없음** — 화면(assets/viewer)과 문서를 모두 폰 안에서만 읽습니다. 광고·추적 없음.
- 서명 키는 저장소에 없습니다. GitHub Actions secrets `HWPVIEWER_KEYSTORE_BASE64`, `HWPVIEWER_KEYSTORE_PASSWORD` 로만 넘깁니다.

## 받는 곳

- GitHub Release: <https://github.com/moonflowergarden123-arch/lecture-board/releases/latest> → `광고없는_한글뷰어.apk` 내려받기
- 또는 저장소 **Actions → Build HWP Viewer APK → 최신 실행 → Artifacts → `hwp-viewer-apk`**

## 설치

1. 폰에서 위 링크를 열어 `광고없는_한글뷰어.apk` 를 내려받습니다.
2. 내려받은 파일을 누르면 "출처를 알 수 없는 앱 설치 허용"을 한 번 묻습니다 → 허용 → 설치.
3. 파일 관리자·브라우저·카톡·메일에서 `.hwp`/`.hwpx` 파일을 누르면 연결 프로그램에 **한글 뷰어**가 나옵니다. ("항상 이 앱으로"를 고르면 다음부터 바로 열립니다)

## 구조

```
hwp-viewer-android/
├─ app/
│  ├─ build.gradle                       (compileSdk 34 · minSdk 24 · targetSdk 34 · Java 17)
│  └─ src/main/
│     ├─ AndroidManifest.xml             VIEW/SEND intent-filter 등록
│     ├─ java/com/thecontentschool/hwpviewer/MainActivity.java
│     ├─ assets/viewer/                  hwp-viewer 웹앱 복사본 (index.html·app.css·app.js·vendor·fonts·icons)
│     └─ res/                            아이콘(mipmap, adaptive icon)·문자열·테마
├─ build.gradle · settings.gradle · gradle.properties
└─ .github/workflows/build-hwp-viewer-apk.yml (저장소 루트: lecture-board/.github/workflows/)
```

## 동작 메모

- **화면 로드**: `WebViewAssetLoader` 로 `https://appassets.androidplatform.net/assets/viewer/index.html` (앱 내부 assets, 로컬).
- **파일 열기(밖에서)**: `ACTION_VIEW`(content·file, 한글 MIME·`.hwp/.hwpx` pathPattern) / `ACTION_SEND` → `ContentResolver` 로 바이트를 읽어 192KB씩 base64 조각으로 `evaluateJavascript` 전달 → `window.__hwpOnChunk(i, b64)` → `window.__hwpOnFile(name, total)` → `openFile()`. 60MB 초과는 안내 토스트. `onNewIntent` 처리(앱이 떠 있는 상태에서 다른 파일을 누르면 그 문서로 교체).
- **앱 안의 "문서 열기"**: `WebChromeClient.onShowFileChooser` → `ACTION_GET_CONTENT` `*/*` 선택기(형식은 파일 첫 바이트 서명으로 판별).
- **본문 복사**: `@JavascriptInterface AndroidBridge.copyText(text)` → 안드로이드 클립보드(웹뷰에서도 100%).
- **뒤로 가기**: 문서 보기 화면이면 첫 화면으로, 첫 화면이면 앱 닫기(`window.__hwpBack`).
- **웹앱과의 관계**: `../hwp-viewer/app.js` 에 추가한 `window.openHwpFromBase64` · `window.__hwpOnChunk` · `window.__hwpOnFile` · `window.__hwpBack` 과 `AndroidBridge` 분기는 브라우저에서는 아무 일도 하지 않아 웹앱 동작이 그대로입니다. `app/src/main/assets/viewer/` 는 그 복사본입니다.

## 로컬 빌드 (선택)

```bash
# JDK 17, Android SDK(platform 34, build-tools 34.0.0), Gradle 8.7
cd hwp-viewer-android
HWPVIEWER_KEYSTORE_FILE=/path/keystore.p12 \
HWPVIEWER_KEYSTORE_PASSWORD=... HWPVIEWER_KEY_ALIAS=hwpviewer \
gradle assembleRelease
# → app/build/outputs/apk/release/app-release.apk
```

## 서명 키 (업데이트용)

빌드 서명 키는 로컬 `hwp-viewer-android-keystore/`(저장소 밖)에 보관하고, GitHub 저장소 secret 두 개에 등록했습니다.
같은 키로 서명해야 새 버전을 덮어 설치할 수 있습니다.
