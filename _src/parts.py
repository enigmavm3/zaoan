BASE = "https://triplehai.com/zaoan/"
LINE_URL = "https://line.me/R/ti/p/@tuwang"
HOME = "/zaoan/"

LINE_ICON = '<span class="line-icon" aria-hidden="true">LINE</span>'

OG_IMAGE = BASE + "img/og-image.jpg"
OG_ALT = "早安圖王：在 LINE 打上名字，AI 做好專屬早安圖、長輩圖、生日與節慶祝福圖"


def head(title, desc, path, body_class="", jsonld="", preload="", root="", stylesheet="", og=None):
    """og：這頁自己的分享預覽圖 (網址, 寬, 高, alt)，沒給就用全站那張。root：頁面到網站根目錄的相對路徑（主題頁在子資料夾，傳 "../"）。"""
    og_image, og_w, og_h, og_alt = og or (OG_IMAGE, 1200, 630, OG_ALT)
    extra_css = f'\n<link rel="stylesheet" href="{stylesheet}">' if stylesheet else ""
    url = BASE + path
    bc = f' class="{body_class}"' if body_class else ""
    return f'''<!doctype html>
<html lang="zh-Hant-TW">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#b11a2a">
<link rel="icon" type="image/png" sizes="192x192" href="{root}img/icon.png">
<link rel="apple-touch-icon" href="{root}img/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:locale" content="zh_TW">
<meta property="og:site_name" content="早安圖王">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_image}">
<meta property="og:image:width" content="{og_w}">
<meta property="og:image:height" content="{og_h}">
<meta property="og:image:alt" content="{og_alt}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{og_image}">
<meta name="twitter:image:alt" content="{og_alt}">
{preload}<style>
__FONT_FACE__
</style>
<link rel="stylesheet" href="{root}style.css">{extra_css}
{jsonld}
<!-- Google Analytics -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-QWQ6SVBYF4"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-QWQ6SVBYF4');
  // 加 LINE 好友按鈕點擊 → GA4 重要事件 add_friend_click（location＝按鈕所在區塊）
  // 2026-12-21 起每張範例圖的領圖連結（line.me/R/oaMessage，加好友後送出預填文字領圖）也算；有 data-img 時多帶 image_name
  document.addEventListener('click', function (e) {{
    var a = e.target.closest && e.target.closest('a[href*="line.me/R/ti/p"], a[href*="line.me/R/oaMessage"]');
    if (!a) return;
    var box = a.closest('section[id], .hero, header, footer, .float-cta');
    var loc = box ? (box.id || (box.classList.contains('hero') ? 'hero' : box.tagName.toLowerCase())) : 'other';
    if (box && box.classList && box.classList.contains('float-cta')) loc = 'float';
    // 主題頁的 CTA 區塊用 data-ga-loc 指定（＝頁面 slug）
    var tagged = a.closest('[data-ga-loc]');
    if (tagged) loc = tagged.getAttribute('data-ga-loc');
    var params = {{
      location: loc,
      page: location.pathname,
      transport_type: 'beacon'
    }};
    var img = a.getAttribute('data-img');
    if (img) params.image_name = img;
    gtag('event', 'add_friend_click', params);
  }});
</script>
</head>
<body{bc}>
<a class="skip" href="#main">跳到主要內容</a>
'''


# (頁面代號, 連結, 文字)；首頁一律連 /zaoan/（canonical），不要連 index.html
NAV = [("index.html", HOME, "首頁"), ("pricing.html", "pricing.html", "價目與退款"),
       ("terms.html", "terms.html", "服務條款"), ("privacy.html", "privacy.html", "隱私權政策")]


def header(current, root=""):
    links = "\n".join(
        f'      <a href="{h if h.startswith("/") else root + h}"{" aria-current=\"page\"" if k == current else ""}>{t}</a>'
        for k, h, t in NAV
    )
    return f'''<header class="topbar">
  <div class="topbar-in">
    <a class="brand" href="{HOME}">
      <span class="seal" aria-hidden="true">王</span>
      <span class="brand-text">
        <span class="brand-name">早安圖王</span>
        <span class="brand-sub">ZAOANTU · SINCE 2026</span>
      </span>
    </a>
    <nav class="nav" aria-label="主選單">
{links}
    </nav>
    <a class="top-cta" href="{LINE_URL}" rel="noopener">加 LINE 好友</a>
  </div>
</header>
'''


def qr_desk(root="", cls=""):
    """電腦（滑鼠指標＋寬螢幕）才顯示的加好友 QR code：電腦點加好友只會跳到 LINE 的 QR 頁，直接給 QR 少一步。
    手機、平板（觸控）一律不顯示（style.css .qr-desk）；loading=lazy＋display:none 時手機也不會下載。
    img/line-qr.png＝https://line.me/R/ti/p/@tuwang（33×33 模組、每格 10px），顯示 165px＝每格 5px 才不糊。"""
    c = f"qr-desk {cls}".strip()
    return (f'<div class="{c}"><img src="{root}img/line-qr.png" width="165" height="165" loading="lazy" decoding="async" '
            f'alt="早安圖王 LINE 加好友 QR code"><p>用手機 LINE 掃描，<br>加好友免費做 5 張</p></div>')


def footer(float_cta=False, root="", float_text="加 LINE・領 5 張"):
    fl = f'''
<div class="float-cta">
  <a href="{LINE_URL}" rel="noopener">{LINE_ICON}<span>{float_text}</span></a>
</div>''' if float_cta else ""
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <div class="foot-brand">
          <span class="seal sm" aria-hidden="true">王</span>
          <span><b>早安圖王</b><br>為台灣長輩設計的 LINE 祝福圖服務</span>
        </div>
        <p>艾鐸有限公司・統一編號 62222415</p>
        <p>客服信箱：<a href="mailto:contact@triplehai.com">contact@triplehai.com</a></p>
        <p>LINE 官方帳號 ID：<a href="{LINE_URL}" rel="noopener">@tuwang</a></p>      </div>
      <ul class="foot-links">
        <li><a href="{root}terms.html">服務條款</a></li>
        <li><a href="{root}privacy.html">隱私權政策</a></li>
        <li><a href="{root}pricing.html">價目與退款</a></li>
      </ul>
      {qr_desk(root, "foot-qr")}
    </div>
    <p class="copy">© 2026 艾鐸有限公司　早安圖王</p>
  </div>
</footer>{fl}
</body>
</html>
'''


def line_btn(text="加好友・領 5 張免費", cls=""):
    c = f"btn-line {cls}".strip()
    return f'<a class="{c}" href="{LINE_URL}" rel="noopener">{LINE_ICON}<span>{text}</span></a>'


# 加好友按鈕旁的安心小字（2026-12-17 用戶定稿，一字不改）：訪客怕詐騙不敢加，點擊流程不變、只多一行字。
# 一律放在 <a> 外面，點字不會觸發 add_friend_click。三段各自 inline-block，窄螢幕只在「・」處斷行；
# 手機（≤560px）斷在第二個「・」，那個「・」藏起來（換行就是停頓，同 .pic-line 的逗號）。
# ✔ 後接 U+FE0E（文字樣式），避免 iOS／Android 畫成彩色 emoji 而吃不到綠色；子集字型沒有 U+2714，由系統字型補。
def trust_line(cls=""):
    c = f"trust-line {cls}".strip()
    return (f'<p class="{c}"><span><span class="tl-ok" aria-hidden="true">✔︎</span> LINE 官方認證帳號・</span>'
            f'<span>艾鐸有限公司經營<i>・</i></span><span>不用綁卡、不會要你匯款或給密碼</span></p>')
