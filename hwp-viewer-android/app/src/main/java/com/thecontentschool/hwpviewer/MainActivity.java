package com.thecontentschool.hwpviewer;

import android.annotation.SuppressLint;
import android.app.Activity;
import android.content.ClipData;
import android.content.ClipboardManager;
import android.content.Context;
import android.content.Intent;
import android.database.Cursor;
import android.graphics.Color;
import android.net.Uri;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.provider.OpenableColumns;
import android.util.Base64;
import android.view.ViewGroup;
import android.webkit.JavascriptInterface;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.widget.Toast;

import androidx.annotation.Nullable;
import androidx.webkit.WebViewAssetLoader;
import androidx.webkit.WebViewClientCompat;

import org.json.JSONObject;

import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

/**
 * 광고 없는 한글 뷰어 — 안드로이드 껍데기(WebView).
 *
 * - 화면은 앱 안에 들어 있는 assets/viewer/index.html.
 *   WebViewAssetLoader 로 https://appassets.androidplatform.net/assets/viewer/ 주소를 로컬에서 열어 줍니다.
 *   인터넷 권한이 없어 문서가 밖으로 나가지 않습니다.
 * - 파일 관리자·브라우저·카톡·메일에서 .hwp/.hwpx 를 열면(ACTION_VIEW) 또는 공유하면(ACTION_SEND)
 *   ContentResolver 로 바이트를 읽어 base64 조각으로 웹뷰에 넘기고
 *   window.__hwpOnChunk(...) → window.__hwpOnFile(이름, 조각 수) 를 불러 문서를 띄웁니다.
 * - 앱 안의 "문서 열기" 버튼은 onShowFileChooser 로,
 *   "본문 복사" 는 AndroidBridge.copyText 로 처리합니다.
 */
public class MainActivity extends Activity {

    private static final String APP_URL = "https://appassets.androidplatform.net/assets/viewer/index.html";
    private static final int REQ_FILE_CHOOSER = 1001;
    private static final int MAX_BYTES = 60 * 1024 * 1024; /* app.js 의 MAX_BYTES 와 같습니다 */
    private static final int CHUNK_BYTES = 192 * 1024;     /* evaluateJavascript 한 번에 넘기는 원본 바이트 수 */

    private WebView webView;
    private ValueCallback<Uri[]> filePathCallback;

    private final Handler mainHandler = new Handler(Looper.getMainLooper());
    private final ExecutorService ioExecutor = Executors.newSingleThreadExecutor();

    private boolean pageReady = false;
    private String pendingName = null;
    private byte[] pendingBytes = null;

    @SuppressLint("SetJavaScriptEnabled")
    @Override
    protected void onCreate(@Nullable Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        getWindow().setStatusBarColor(Color.WHITE);
        getWindow().setNavigationBarColor(Color.WHITE);

        webView = new WebView(this);
        webView.setBackgroundColor(Color.WHITE);
        setContentView(webView, new ViewGroup.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));

        WebSettings settings = webView.getSettings();
        settings.setJavaScriptEnabled(true);
        settings.setDomStorageEnabled(true);        /* 글자 크기(localStorage) 저장 */
        settings.setAllowFileAccess(false);
        settings.setAllowContentAccess(false);      /* content:// 파일은 ContentResolver 로 직접 읽습니다 */
        settings.setSupportZoom(true);
        settings.setBuiltInZoomControls(false);
        settings.setDisplayZoomControls(false);
        settings.setMediaPlaybackRequiresUserGesture(true);
        settings.setTextZoom(100);

        final WebViewAssetLoader assetLoader = new WebViewAssetLoader.Builder()
                .setDomain("appassets.androidplatform.net")
                .addPathHandler("/assets/", new WebViewAssetLoader.AssetsPathHandler(this))
                .build();

        webView.setWebViewClient(new WebViewClientCompat() {
            @Override
            public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request) {
                return assetLoader.shouldInterceptRequest(request.getUrl());
            }

            @Override
            public void onPageFinished(WebView view, String url) {
                super.onPageFinished(view, url);
                markPageReady();
            }
        });

        webView.setWebChromeClient(new WebChromeClient() {
            @Override
            public boolean onShowFileChooser(WebView view, ValueCallback<Uri[]> callback, FileChooserParams params) {
                if (filePathCallback != null) filePathCallback.onReceiveValue(null);
                filePathCallback = callback;

                /* .hwp·.hwpx 가 기기마다 어떤 형식으로 분류돼 있어도 고를 수 있게 "전체 파일" 선택기를 엽니다.
                   (형식 판별은 app.js 가 파일 첫 바이트 서명으로 합니다) */
                Intent intent = new Intent(Intent.ACTION_GET_CONTENT);
                intent.addCategory(Intent.CATEGORY_OPENABLE);
                intent.setType("*/*");
                try {
                    startActivityForResult(intent, REQ_FILE_CHOOSER);
                } catch (Exception e) {
                    filePathCallback = null;
                    Toast.makeText(MainActivity.this, R.string.err_no_picker, Toast.LENGTH_SHORT).show();
                    return false;
                }
                return true;
            }
        });

        webView.addJavascriptInterface(new AndroidBridge(), "AndroidBridge");
        webView.loadUrl(APP_URL);
        handleIncomingIntent(getIntent());
    }

    @Override
    protected void onNewIntent(Intent intent) {
        super.onNewIntent(intent);
        setIntent(intent);
        handleIncomingIntent(intent);
    }

    /* ───────────────────────── 밖에서 열린 파일 받기 ───────────────────────── */

    private void handleIncomingIntent(@Nullable Intent intent) {
        if (intent == null) return;
        String action = intent.getAction();
        Uri uri = null;
        if (Intent.ACTION_VIEW.equals(action)) {
            uri = intent.getData();
        } else if (Intent.ACTION_SEND.equals(action)) {
            uri = getSharedUri(intent);
        }
        if (uri == null) return;
        loadUri(uri);
    }

    private static Uri getSharedUri(Intent intent) {
        Bundle extras = intent.getExtras();
        if (extras != null) {
            Object stream = extras.get(Intent.EXTRA_STREAM);
            if (stream instanceof Uri) return (Uri) stream;
        }
        ClipData clip = intent.getClipData();
        if (clip != null && clip.getItemCount() > 0) {
            Uri uri = clip.getItemAt(0).getUri();
            if (uri != null) return uri;
        }
        return null;
    }

    private void loadUri(final Uri uri) {
        ioExecutor.execute(new Runnable() {
            @Override
            public void run() {
                try {
                    final byte[] bytes = readAllBytes(uri);
                    final String name = resolveDisplayName(uri);
                    mainHandler.post(new Runnable() {
                        @Override
                        public void run() {
                            deliverToPage(name, bytes);
                        }
                    });
                } catch (TooBigException e) {
                    mainHandler.post(new Runnable() {
                        @Override
                        public void run() {
                            Toast.makeText(MainActivity.this, R.string.err_too_big, Toast.LENGTH_LONG).show();
                        }
                    });
                } catch (Exception e) {
                    mainHandler.post(new Runnable() {
                        @Override
                        public void run() {
                            Toast.makeText(MainActivity.this, R.string.err_read_failed, Toast.LENGTH_LONG).show();
                        }
                    });
                }
            }
        });
    }

    /** 파일 바이트를 base64 조각으로 나눠 웹뷰에 넘깁니다. (큰 파일도 evaluateJavascript 한도를 넘지 않게) */
    private void deliverToPage(String name, byte[] data) {
        if (webView == null) return;
        if (!pageReady) {
            pendingName = name;
            pendingBytes = data;
            return;
        }
        pendingName = null;
        pendingBytes = null;

        int total = (data.length + CHUNK_BYTES - 1) / CHUNK_BYTES;
        for (int i = 0; i < total; i++) {
            int start = i * CHUNK_BYTES;
            int len = Math.min(CHUNK_BYTES, data.length - start);
            String base64 = Base64.encodeToString(data, start, len, Base64.NO_WRAP);
            webView.evaluateJavascript(
                    "window.__hwpOnChunk && window.__hwpOnChunk(" + i + ",'" + base64 + "');", null);
        }
        webView.evaluateJavascript(
                "window.__hwpOnFile && window.__hwpOnFile(" + JSONObject.quote(name) + "," + total + ");", null);
    }

    private void markPageReady() {
        if (pageReady) return;
        pageReady = true;
        if (pendingBytes != null) {
            String name = pendingName != null ? pendingName : "문서";
            byte[] bytes = pendingBytes;
            pendingName = null;
            pendingBytes = null;
            deliverToPage(name, bytes);
        }
    }

    private byte[] readAllBytes(Uri uri) throws IOException {
        InputStream in = getContentResolver().openInputStream(uri);
        if (in == null) throw new IOException("openInputStream returned null");
        try {
            ByteArrayOutputStream out = new ByteArrayOutputStream();
            byte[] buffer = new byte[64 * 1024];
            long total = 0;
            int read;
            while ((read = in.read(buffer)) != -1) {
                total += read;
                if (total > MAX_BYTES) throw new TooBigException();
                out.write(buffer, 0, read);
            }
            return out.toByteArray();
        } finally {
            try { in.close(); } catch (IOException ignored) { }
        }
    }

    private String resolveDisplayName(Uri uri) {
        String name = null;
        if ("content".equals(uri.getScheme())) {
            try (Cursor cursor = getContentResolver().query(
                    uri, new String[]{OpenableColumns.DISPLAY_NAME}, null, null, null)) {
                if (cursor != null && cursor.moveToFirst()) {
                    int index = cursor.getColumnIndex(OpenableColumns.DISPLAY_NAME);
                    if (index >= 0) {
                        String value = cursor.getString(index);
                        if (value != null && !value.trim().isEmpty()) name = value;
                    }
                }
            } catch (Exception ignored) { }
        }
        if (name == null) {
            String last = uri.getLastPathSegment();
            if (last != null) {
                last = Uri.decode(last);
                int slash = last.lastIndexOf('/');
                if (slash >= 0) last = last.substring(slash + 1);
                if (!last.trim().isEmpty()) name = last;
            }
        }
        if (name == null) name = "문서";

        /* 확장자가 없으면 MIME 형식으로 붙여 줍니다 */
        if (name.indexOf('.') < 0) {
            String mime = null;
            try { mime = getContentResolver().getType(uri); } catch (Exception ignored) { }
            if (mime != null) {
                String lower = mime.toLowerCase();
                if (lower.contains("hwpx")) name += ".hwpx";
                else if (lower.contains("hwp")) name += ".hwp";
            }
        }
        return name;
    }

    /* ───────────────────────── 앱 안의 "문서 열기" 선택기 ───────────────────────── */

    @Override
    protected void onActivityResult(int requestCode, int resultCode, Intent data) {
        if (requestCode == REQ_FILE_CHOOSER) {
            if (filePathCallback != null) {
                Uri[] result = WebChromeClient.FileChooserParams.parseResult(resultCode, data);
                filePathCallback.onReceiveValue(result);
                filePathCallback = null;
            }
            return;
        }
        super.onActivityResult(requestCode, resultCode, data);
    }

    /* ───────────────────────── 뒤로 가기 · 생명주기 ───────────────────────── */

    @Override
    @SuppressWarnings("deprecation")
    public void onBackPressed() {
        if (webView == null) {
            super.onBackPressed();
            return;
        }
        /* 문서 보기 화면이면 첫 화면으로 돌아가고, 첫 화면이면 앱을 닫습니다 */
        webView.evaluateJavascript(
                "window.__hwpBack ? (window.__hwpBack() ? '1' : '0') : '0'",
                new ValueCallback<String>() {
                    @Override
                    public void onReceiveValue(String value) {
                        if (!"\"1\"".equals(value)) {
                            finish();
                        }
                    }
                });
    }

    @Override
    protected void onDestroy() {
        if (webView != null) {
            webView.removeJavascriptInterface("AndroidBridge");
            webView.destroy();
            webView = null;
        }
        ioExecutor.shutdownNow();
        super.onDestroy();
    }

    private static class TooBigException extends IOException { }

    /* ───────────────────────── 웹뷰 ↔ 앱 연결(JavaScriptInterface) ───────────────────────── */

    /** WebView 의 자바스크립트에서 window.AndroidBridge 로 접근합니다. (리플렉션 접근을 위해 public) */
    public class AndroidBridge {

        /** app.js 가 준비를 마치면 알려 줍니다. 밀려 있던 문서를 그때 엽니다. */
        @JavascriptInterface
        public void onReady() {
            mainHandler.post(new Runnable() {
                @Override
                public void run() {
                    markPageReady();
                }
            });
        }

        /** "본문 복사" — 웹뷰에서도 100% 동작하도록 안드로이드 클립보드에 직접 넣습니다. */
        @JavascriptInterface
        public boolean copyText(String text) {
            if (text == null) return false;
            try {
                ClipboardManager clipboard = (ClipboardManager) getSystemService(Context.CLIPBOARD_SERVICE);
                if (clipboard == null) return false;
                clipboard.setPrimaryClip(ClipData.newPlainText(getString(R.string.app_name), text));
                return true;
            } catch (Exception e) {
                return false;
            }
        }

        @JavascriptInterface
        public boolean isAndroidApp() {
            return true;
        }
    }
}
