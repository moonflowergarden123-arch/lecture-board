# 광고 없는 한글 뷰어 — ProGuard 규칙 (minifyEnabled false 라서 지금은 쓰이지 않지만, 나중에 켤 때를 위해 둡니다)
-keepclassmembers class com.thecontentschool.hwpviewer.MainActivity$AndroidBridge {
    @android.webkit.JavascriptInterface <methods>;
}
