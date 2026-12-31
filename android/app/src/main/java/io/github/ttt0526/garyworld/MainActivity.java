package io.github.ttt0526.garyworld;

import android.app.Activity;
import android.Manifest;
import android.app.AlertDialog;
import android.content.ActivityNotFoundException;
import android.content.ContentValues;
import android.content.Intent;
import android.content.pm.ActivityInfo;
import android.content.pm.PackageInfo;
import android.content.pm.PackageManager;
import android.graphics.Insets;
import android.graphics.Rect;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.provider.MediaStore;
import android.util.Base64;
import android.view.ViewGroup;
import android.view.WindowInsets;
import android.view.WindowInsetsController;
import android.view.WindowManager;
import android.view.View;
import android.webkit.JavascriptInterface;
import android.webkit.PermissionRequest;
import android.webkit.RenderProcessGoneDetail;
import android.webkit.ServiceWorkerClient;
import android.webkit.ServiceWorkerController;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.FrameLayout;
import android.widget.Toast;

import com.google.android.play.core.appupdate.AppUpdateInfo;
import com.google.android.play.core.appupdate.AppUpdateManager;
import com.google.android.play.core.appupdate.AppUpdateManagerFactory;
import com.google.android.play.core.appupdate.AppUpdateOptions;
import com.google.android.play.core.install.model.AppUpdateType;
import com.google.android.play.core.install.model.UpdateAvailability;

import java.io.ByteArrayInputStream;
import java.io.File;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.util.HashMap;
import java.util.Map;

/** 游戏文件全部装在 App 里，没有网络也能玩。网址和网页版一样，好友链接两边通用。 */
public class MainActivity extends Activity {
    static final String HOST = "ttt0526.github.io", ROOT = "/workbench-info/", HOME = "https://" + HOST + ROOT + "app/";
    private WebView web;
    private long backAt, goneAt, askedAt;
    private AppUpdateManager store;
    private AppUpdateInfo news;
    private int gone;
    private PermissionRequest mic;

    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        if (Build.VERSION.SDK_INT >= 28) {
            WindowManager.LayoutParams p = getWindow().getAttributes();
            p.layoutInDisplayCutoutMode = WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_SHORT_EDGES;
            getWindow().setAttributes(p);
        }
        noWorker();
        open(HOME);
        oldWebView();
    }

    /** 网页版的离线缓存（Service Worker）会绕过包里的文件，去拿网站的旧文件。开画面之前清掉，也不让它再装。存档在别的文件夹，不会动到。 */
    private void noWorker() {
        for (String p : new String[]{"app_webview/Default/Service Worker", "app_webview/Service Worker"}) wipe(new File(getDataDir(), p));
        ServiceWorkerController.getInstance().setServiceWorkerClient(new ServiceWorkerClient() {
            @Override
            public WebResourceResponse shouldInterceptRequest(WebResourceRequest r) {
                return new WebResourceResponse("text/plain", "utf-8", 404, "Not Found", new HashMap<>(), new ByteArrayInputStream(new byte[0]));
            }
        });
    }

    private static void wipe(File f) {
        File[] l = f.listFiles();
        if (l != null) for (File x : l) wipe(x);
        f.delete();
    }

    /** 太旧的 WebView 跑不动 3D 画面，请玩家去更新 */
    private void oldWebView() {
        PackageInfo p = WebView.getCurrentWebViewPackage();
        int v = 999;
        try {
            if (p != null) v = Integer.parseInt(p.versionName.split("\\.")[0]);
        } catch (RuntimeException e) {
            return;
        }
        if (v >= 95) return;
        new AlertDialog.Builder(this).setTitle("要先更新一下").setMessage("这台手机的「Android System WebView」太旧，游戏可能打不开。去 Play 商店更新后再玩。")
                .setPositiveButton("去更新", (d, w) -> outside(new Intent(Intent.ACTION_VIEW, Uri.parse("https://play.google.com/store/apps/details?id=" + p.packageName))))
                .setNegativeButton("先试试", null).show();
    }

    private void open(String url) {
        web = new WebView(this);
        web.setBackgroundColor(getColor(R.color.bg));
        web.setOverScrollMode(View.OVER_SCROLL_NEVER);
        // 只有输入框可以长按（贴上文字），其他地方长按是游戏自己的说明
        web.setOnLongClickListener(v -> web.getHitTestResult().getType() != WebView.HitTestResult.EDIT_TEXT_TYPE);
        web.setFocusable(true);
        web.setFocusableInTouchMode(true);
        web.setHapticFeedbackEnabled(false);
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setAllowFileAccess(false);
        s.setAllowContentAccess(false);
        s.setTextZoom(100);
        s.setSupportZoom(false);
        web.addJavascriptInterface(new Bridge(), "GApp");
        web.setWebViewClient(new Client());
        web.setWebChromeClient(new Mic());
        FrameLayout box = new FrameLayout(this);
        box.addView(web, new FrameLayout.LayoutParams(-1, -1));
        keyboard(box);
        setContentView(box, new ViewGroup.LayoutParams(-1, -1));
        web.requestFocus();
        web.loadUrl(url);
        full();
    }

    /** 全屏的时候系统不会帮忙让位，键盘会盖住输入框：键盘多高，画面就让出多高 */
    private static void keyboard(View box) {
        if (Build.VERSION.SDK_INT >= 30) {
            box.setOnApplyWindowInsetsListener((v, in) -> {
                v.setPadding(0, 0, 0, in.getInsets(WindowInsets.Type.ime()).bottom);
                return new WindowInsets.Builder(in).setInsets(WindowInsets.Type.ime(), Insets.NONE).build();
            });
        } else {
            box.getViewTreeObserver().addOnGlobalLayoutListener(() -> {
                Rect r = new Rect();
                box.getWindowVisibleDisplayFrame(r);
                int h = box.getRootView().getHeight(), k = h - r.bottom, p = k > h * .15 ? k : 0;
                if (box.getPaddingBottom() != p) box.setPadding(0, 0, 0, p);
            });
        }
    }

    /** 全屏，状态栏和导航条收起来 */
    private void full() {
        if (Build.VERSION.SDK_INT >= 30) {
            getWindow().setDecorFitsSystemWindows(false);
            WindowInsetsController c = getWindow().getInsetsController();
            if (c != null) {
                c.setSystemBarsBehavior(WindowInsetsController.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE);
                c.hide(WindowInsets.Type.systemBars());
            }
        } else {
            getWindow().getDecorView().setSystemUiVisibility(View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY | View.SYSTEM_UI_FLAG_FULLSCREEN
                    | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_LAYOUT_STABLE
                    | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
        }
    }

    @Override
    public void onWindowFocusChanged(boolean has) {
        super.onWindowFocusChanged(has);
        if (has) full();
    }

    @Override
    protected void onPause() {
        super.onPause();
        web.onPause();
    }

    @Override
    protected void onResume() {
        super.onResume();
        web.onResume();
        checkUpdate();
    }

    @Override
    protected void onDestroy() {
        web.destroy();
        super.onDestroy();
    }

    /** 返回键先关掉打开的框，再回岛上，最后才离开 */
    @Override
    public void onBackPressed() {
        web.evaluateJavascript("window.BACK?BACK():0", r -> {
            if ("1".equals(r)) return;
            long now = System.currentTimeMillis();
            if (now - backAt < 2500) {
                finish();
                return;
            }
            backAt = now;
            Toast.makeText(this, "再按一次离开游戏", Toast.LENGTH_SHORT).show();
        });
    }

    /** 问 Play 商店有没有新版本。有就叫游戏画面跳出提示；更新到一半离开过，回来接着装 */
    private void checkUpdate() {
        long now = System.currentTimeMillis();
        if (now - askedAt < 60000) return;
        askedAt = now;
        try {
            store = AppUpdateManagerFactory.create(this);
            store.getAppUpdateInfo().addOnSuccessListener(i -> {
                news = i;
                if (i.updateAvailability() == UpdateAvailability.DEVELOPER_TRIGGERED_UPDATE_IN_PROGRESS) update();
                else if (i.updateAvailability() == UpdateAvailability.UPDATE_AVAILABLE)
                    web.postDelayed(() -> web.evaluateJavascript("window.UPD&&UPD()", null), 4000);
            });
        } catch (RuntimeException e) {
            // 不是从 Play 商店装的，或手机没有商店：不提示
        }
    }

    private void update() {
        AppUpdateInfo i = news;
        news = null;
        try {
            if (i != null && i.isUpdateTypeAllowed(AppUpdateType.IMMEDIATE)) {
                store.startUpdateFlow(i, this, AppUpdateOptions.defaultOptions(AppUpdateType.IMMEDIATE));
                askedAt = 0;
                return;
            }
        } catch (RuntimeException e) {
            // 不行就直接开商店页面
        }
        outside(new Intent(Intent.ACTION_VIEW, Uri.parse("https://play.google.com/store/apps/details?id=" + getPackageName())));
    }

    private void outside(Intent i) {
        try {
            startActivity(i);
        } catch (ActivityNotFoundException e) {
            Toast.makeText(this, "没有可以打开的 App", Toast.LENGTH_SHORT).show();
        }
    }

    /** 发语音才会用到麦克风：第一次按的时候问，不给也能打字。其他东西（相机、位置）一律不给。 */
    final class Mic extends WebChromeClient {
        @Override
        public void onPermissionRequest(PermissionRequest r) {
            runOnUiThread(() -> {
                boolean ok = r.getOrigin() != null && HOST.equals(r.getOrigin().getHost()) && r.getResources().length == 1
                        && PermissionRequest.RESOURCE_AUDIO_CAPTURE.equals(r.getResources()[0]);
                if (!ok) {
                    r.deny();
                } else if (checkSelfPermission(Manifest.permission.RECORD_AUDIO) == PackageManager.PERMISSION_GRANTED) {
                    r.grant(new String[]{PermissionRequest.RESOURCE_AUDIO_CAPTURE});
                } else {
                    if (mic != null) mic.deny();
                    mic = r;
                    requestPermissions(new String[]{Manifest.permission.RECORD_AUDIO}, 7);
                }
            });
        }
    }

    @Override
    public void onRequestPermissionsResult(int code, String[] names, int[] got) {
        super.onRequestPermissionsResult(code, names, got);
        if (code != 7 || mic == null) return;
        if (got.length > 0 && got[0] == PackageManager.PERMISSION_GRANTED) mic.grant(new String[]{PermissionRequest.RESOURCE_AUDIO_CAPTURE});
        else mic.deny();
        mic = null;
    }

    final class Bridge {
        /** 每个游戏固定一种拿法：l 是横的（左右两边都可以），其他是直的 */
        @JavascriptInterface
        public void orient(String m) {
            int o = "l".equals(m) ? ActivityInfo.SCREEN_ORIENTATION_SENSOR_LANDSCAPE : ActivityInfo.SCREEN_ORIENTATION_PORTRAIT;
            runOnUiThread(() -> setRequestedOrientation(o));
        }

        /** 玩家按了「现在更新」 */
        @JavascriptInterface
        public void update() {
            runOnUiThread(MainActivity.this::update);
        }

        /** 只有自己的页面能叫到这里：别的网址都在浏览器打开。 */
        @JavascriptInterface
        public void share(String text, String jpg) {
            Intent i = new Intent(Intent.ACTION_SEND).putExtra(Intent.EXTRA_TEXT, text).setType("text/plain");
            if (jpg != null && !jpg.isEmpty() && Build.VERSION.SDK_INT >= 29) try {
                ContentValues v = new ContentValues();
                v.put(MediaStore.Images.Media.DISPLAY_NAME, "gary-" + System.currentTimeMillis() + ".jpg");
                v.put(MediaStore.Images.Media.MIME_TYPE, "image/jpeg");
                v.put(MediaStore.Images.Media.RELATIVE_PATH, "Pictures/Gary");
                Uri u = getContentResolver().insert(MediaStore.Images.Media.EXTERNAL_CONTENT_URI, v);
                if (u != null) {
                    try (OutputStream o = getContentResolver().openOutputStream(u)) {
                        o.write(Base64.decode(jpg, Base64.DEFAULT));
                    }
                    i.setType("image/jpeg").putExtra(Intent.EXTRA_STREAM, u).addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION);
                }
            } catch (IOException | RuntimeException e) {
                // 图片存不了就只分享文字
            }
            runOnUiThread(() -> outside(Intent.createChooser(i, null)));
        }
    }

    final class Client extends WebViewClient {
        private final Map<String, String> types = new HashMap<>();

        Client() {
            String[] t = {"html", "text/html", "js", "text/javascript", "css", "text/css", "json", "application/json", "txt", "text/plain",
                    "png", "image/png", "jpg", "image/jpeg", "webp", "image/webp", "glb", "model/gltf-binary"};
            for (int i = 0; i < t.length; i += 2) types.put(t[i], t[i + 1]);
        }

        private boolean ours(Uri u) {
            return "https".equals(u.getScheme()) && HOST.equals(u.getHost()) && u.getPath() != null && u.getPath().startsWith(ROOT + "app/");
        }

        @Override
        public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) {
            Uri u = r.getUrl();
            if (!ours(u)) return null;
            String p = u.getPath().substring(ROOT.length());
            if (p.endsWith("/")) p += "index.html";
            Map<String, String> h = new HashMap<>();
            h.put("Cache-Control", "no-cache");
            try {
                InputStream in = getAssets().open(p);
                String m = types.get(p.substring(p.lastIndexOf('.') + 1));
                boolean text = m != null && (m.startsWith("text/") || m.endsWith("json"));
                return new WebResourceResponse(m == null ? "application/octet-stream" : m, text ? "utf-8" : null, 200, "OK", h, in);
            } catch (IOException e) {
                return new WebResourceResponse("text/plain", "utf-8", 404, "Not Found", h, new ByteArrayInputStream(new byte[0]));
            }
        }

        @Override
        public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) {
            if (ours(r.getUrl())) return false;
            if ("https".equals(r.getUrl().getScheme())) outside(new Intent(Intent.ACTION_VIEW, r.getUrl()));
            return true;
        }

        /** 手机记忆体不够时画面会被系统收掉：重新打开，不要整个闪退 */
        @Override
        public boolean onRenderProcessGone(WebView v, RenderProcessGoneDetail d) {
            if (v != web) return true;
            ((ViewGroup) v.getParent()).removeView(v);
            v.destroy();
            long now = System.currentTimeMillis();
            gone = now - goneAt < 60000 ? gone + 1 : 1;
            goneAt = now;
            open(gone < 3 ? HOME : "about:blank");
            if (gone >= 3) new AlertDialog.Builder(MainActivity.this).setTitle("画面打不开").setMessage("先关掉别的 App，再试一次。还是不行的话，去 Play 商店更新「Android System WebView」。进度不会不见。")
                    .setCancelable(false).setPositiveButton("再试一次", (q, w) -> { gone = 0; web.loadUrl(HOME); }).setNegativeButton("离开", (q, w) -> finish()).show();
            return true;
        }
    }
}
