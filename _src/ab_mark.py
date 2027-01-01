"""A/B 測試：範例圖右下角印「早安圖王」小字（b 組）對原圖（a 組）。2026-12-31 負責人核准做測試並選定樣子。

整個關掉：AB_MARK_PAGES 改成空的 () 再 build，頁面就和沒做測試時逐字相同（印字版檔案留在 img-m/，不要了再手動刪）。

- 原本的 {slug}/img/*.webp、*.jpg 不動（Google 已收錄；.jpg 是 LINE 機器人要抓的）。印字版另存 {slug}/img-m/{同檔名}.webp，
  build 時自動補：已存在且比原圖新就跳過。改了字的樣子要先刪掉 img-m/ 再 build。
- HTML 裡的 src、sitemap、JSON-LD、領圖連結一律是原圖；換圖只在瀏覽器裡做，而且等訪客第一次操作頁面才分組、換圖。
- 自己預覽：網址後面加 ?mark=b（例 /zaoan/cold-weather/?mark=b），捲一下就看到印字版，不算進測試。
- 這幾頁加新圖時，印字版會自動產生，但右下角有沒有壓到圖上的字要自己看過；有壓到就加進 AB_MARK_SKIP。
- GA4 事件（每次開頁每種最多一次）：ab_mark_a_view／ab_mark_b_view（分組完成）、ab_mark_*_save（跟著 image_save_intent）、
  ab_mark_*_add（跟著 add_friend_click）。b 組長按的那張圖當時沒印字時，save 多帶 mark_state：
  pending＝還沒換好、failed＝印字版載入失敗、skip＝這張排除在外。
"""
import json
import os
import re

from PIL import Image, ImageDraw, ImageFilter, ImageFont

AB_MARK_PAGES = ("cold-weather", "chinese-new-year", "cny-eve", "cny-day1", "caishen", "kaigong")
# 右下角會壓到圖上原有文字的圖（檔名）。檔名含 duguang 的圖（負責人自己定稿的）一律排除，不用列
AB_MARK_SKIP = ()

TEXT, FONT_SIZE, SIZE, QUALITY = "早安圖王", 26, 800, 88
# Noto Serif TC Black 只留這四個字的子集（授權 OFL，見同資料夾 OFL.txt）
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ab_mark_font", "NotoSerifTC-Black-mark.ttf")


def on(topic):
    return topic["slug"] in AB_MARK_PAGES


def skipped(name):
    return "duguang" in name or name in AB_MARK_SKIP


def draw_mark(im):
    """右下角白字加柔和陰影（負責人選定的樣子，不要改數字）。"""
    font = ImageFont.truetype(FONT, FONT_SIZE)
    xy = (SIZE - ImageDraw.Draw(im).textlength(TEXT, font=font) - 22, SIZE - FONT_SIZE - 24)
    shadow = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(shadow).text(xy, TEXT, font=font, fill=(0, 0, 0, 170))
    shadow = shadow.filter(ImageFilter.GaussianBlur(3))
    words = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(words).text(xy, TEXT, font=font, fill=(255, 255, 255, 225))
    out = im.convert("RGBA")
    for layer in (shadow, shadow, words):  # 陰影疊兩次，亮底才看得到白字
        out = Image.alpha_composite(out, layer)
    return out.convert("RGB")


def ensure_marked(topics, site_dir, images_of):
    """測試頁的每張範例圖補一份印字版 img-m/{同檔名}.webp；排除或已不在頁面上的圖，舊的印字版刪掉。
    回傳 (張數, 總位元組, 這次新產生的張數, 排除的圖)。"""
    count = total = made = 0
    skips = []
    for t in filter(on, topics):
        src_dir, out_dir = (os.path.join(site_dir, t["slug"], d) for d in ("img", "img-m"))
        os.makedirs(out_dir, exist_ok=True)
        want = set()
        for _, f, *_ in images_of(t):
            if skipped(f):
                skips.append(f"{t['slug']}/{f}")
                continue
            want.add(f + ".webp")
            src, out = os.path.join(src_dir, f + ".webp"), os.path.join(out_dir, f + ".webp")
            if not (os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(src)):
                with Image.open(src) as im:
                    assert im.size == (SIZE, SIZE), (src, im.size)
                    draw_mark(im.convert("RGB")).save(out, "WEBP", quality=QUALITY, method=6)
                made += 1
            count += 1
            total += os.path.getsize(out)
        for f in set(os.listdir(out_dir)) - want:
            os.remove(os.path.join(out_dir, f))
    return count, total, made, skips


SCRIPT = r'''<script id="ab-mark">
// 圖右下角小字的 A/B 測試（說明與開關在 _src/ab_mark.py）：a＝原圖、b＝印字版。訪客第一次操作頁面才分組、換圖。
// 只換同一個 <img> 的 src；不 preventDefault、不蓋透明層，原生長按選單照舊
(function () {
  var KEY = 'zaoan_ab_mark', SKIP = __SKIP__;
  var imgs = Array.prototype.slice.call(document.querySelectorAll('.pic img'));
  var slug = document.getElementById('main').getAttribute('data-slug');
  var PREVIEW = /[?&]mark=b(&|$)/.test(location.search);  // 網址加 ?mark=b：自己預覽印字版，不分組、不送測試事件
  var gtag0 = window.gtag, started = false, group = null, sent = {}, state = [];
  var held = null, since = 0, menu = false, waiting = [];  // held＝手指正按著的圖（since＝從何時起）；menu＝長按選單可能還開著

  function pickGroup() {  // 記不住（localStorage 不能用）就不分組：看原圖、不送測試事件
    try {
      var g = localStorage.getItem(KEY);
      if (g !== 'a' && g !== 'b') { localStorage.setItem(KEY, Math.random() < 0.5 ? 'a' : 'b'); g = localStorage.getItem(KEY); }
      return g === 'a' || g === 'b' ? g : null;
    } catch (_) { return null; }
  }
  function send(kind, markState) {
    if (sent[kind]) return;
    sent[kind] = 1;
    var p = {page_slug: slug, transport_type: 'beacon'};
    if (markState) p.mark_state = markState;
    gtag0('event', 'ab_mark_' + group + '_' + kind, p);
  }
  function start() {
    if (started) return;
    started = true;
    ['scroll', 'pointermove', 'keydown'].forEach(function (t) { window.removeEventListener(t, start); });
    group = PREVIEW ? 'b' : gtag0 ? pickGroup() : null;
    if (!group) return;
    if (PREVIEW) { imgs.forEach(swap); return; }
    // 跟著既有事件送：原本的事件先照原樣送出，再送這一組的
    window.gtag = function (cmd, name, p) {
      gtag0.apply(this, arguments);
      if (cmd !== 'event') return;
      if (name === 'image_save_intent') {
        var s = state[p.image_index - 1];
        send('save', group === 'b' && s !== 'shown' ? s : '');
      } else if (name === 'add_friend_click') send('add');
    };
    send('view');
    if (group === 'b') imgs.forEach(swap);
  }

  function whenFree(img, fn) { if (img === held) waiting.push(fn); else fn(); }
  function release() {
    held = null; menu = false;
    waiting.splice(0).forEach(function (fn) { fn(); });
  }
  function isLoaded(img) { return img.complete && img.naturalWidth > 0; }
  function swap(img, i) {
    var src = img.getAttribute('src'), m = src.match(/([\w-]+)\.webp$/);
    if (!m || SKIP.indexOf(m[1]) >= 0) { state[i] = 'skip'; return; }
    state[i] = 'pending';
    var url = 'img-m/' + m[1] + '.webp';
    whenFree(img, function () {
      if (img.getAttribute('loading') === 'lazy' && !isLoaded(img)) direct(img, i, src, url);
      else preload(img, i, url);
    });
  }
  // 還沒載入的 lazy 圖：直接改 src；印字版載入失敗就改回原圖
  function direct(img, i, src, url) {
    function done(e) {
      img.removeEventListener('load', done); img.removeEventListener('error', done);
      if (e.type === 'load') state[i] = 'shown';
      else { state[i] = 'failed'; img.setAttribute('src', src); }
    }
    img.addEventListener('load', done); img.addEventListener('error', done);
    img.setAttribute('src', url);
  }
  // 已載入的圖：印字版先下載、解碼好再換；decoding 改 sync，換的那一格才不會先畫空白
  function preload(img, i, url) {
    var pre = new Image();
    function ready() {
      whenFree(img, function () { img.decoding = 'sync'; img.setAttribute('src', url); state[i] = 'shown'; });
    }
    pre.onload = function () { if (pre.decode) pre.decode().then(ready, ready); else ready(); };
    pre.onerror = function () { state[i] = 'failed'; };
    pre.src = url;
  }

  // 手指按著的那張先不換，放開再換。長按選單可能還開著的時候（收到 contextmenu 或 touchcancel，或按了 0.4 秒以上才放開），
  // 等下一次碰頁面（或滑鼠移動）才換，存圖途中不會被換掉
  function picImg(e) { return e.target && e.target.closest ? e.target.closest('.pic img') : null; }
  var passive = {passive: true};
  document.addEventListener('touchstart', function (e) {
    if (e.touches.length === 1) {
      var img = picImg(e);
      if (img !== held) { release(); held = img; }
      menu = false; since = Date.now();
    }
    start();
  }, passive);
  document.addEventListener('touchend', function (e) {
    if (e.touches.length || menu) return;
    if (held && Date.now() - since >= 400) menu = true; else release();
  }, passive);
  document.addEventListener('touchcancel', function () { if (held) menu = true; }, passive);
  document.addEventListener('contextmenu', function (e) {
    var img = picImg(e);
    if (!img) return;
    if (img !== held) { release(); held = img; }
    menu = true;
  });
  document.addEventListener('pointermove', function (e) { if (menu && e.pointerType === 'mouse') release(); }, passive);
  ['scroll', 'pointermove', 'keydown'].forEach(function (t) { window.addEventListener(t, start, passive); });
})();
</script>
'''


def script(topic, images):
    """頁尾 script；不在測試範圍的頁回傳空字串。"""
    if not on(topic):
        return ""
    return SCRIPT.replace("__SKIP__", json.dumps([f for _, f, *_ in images if skipped(f)]))


def strip(page_html):
    """拿掉測試的 script：開關測試不算頁面內容改變，sitemap 的 lastmod 不跟著動。"""
    return re.sub(r'<script id="ab-mark">[\s\S]*?</script>\n', "", page_html)


def verify(topic, page_html, site_dir, images_of):
    """回傳問題清單（空＝通過）：印字版齊全、只出現在測試的 script 裡。"""
    slug, probs = topic["slug"], []
    if page_html.count('<script id="ab-mark">') != int(on(topic)):
        probs.append(f"{slug}: 測試 script 數量不對")
    if "img-m" in strip(page_html):
        probs.append(f"{slug}: 印字版出現在 HTML 裡")
    if on(topic):
        for _, f, *_ in images_of(topic):
            if os.path.exists(os.path.join(site_dir, slug, "img-m", f + ".webp")) == skipped(f):
                probs.append(f"{slug}: {f} 的印字版" + ("該排除卻還在" if skipped(f) else "不見了"))
    return probs
