"""把 topics.py 的資料組成主題頁 <main> 內容（SEO 第一批、第二批）。

獨立頁可以用選填欄位換掉預設寫法；沒寫這些欄位的頁，輸出和以前完全相同：
- visual：hero_size／hero_alt／hero_mobile（檔名, 寬, 高）／hero_sub＝自己的 hero（沒寫 hero_size 就用農民曆那張的寫法）；
  any_size=True＝圖不是 800×800，寬高直接讀檔、輸出 thumb/ 縮圖的 srcset（build.py 補縮圖），信任小字只放第一區
- no_text（圖檔名集合）＝圖上沒有字，alt 和圖說不寫「寫著…」；captions＝{圖檔名: 圖說}
- visual 的 rooms=True（2027 羊年賀圖）：每個 section 是一個「展間」，頁首的快速選單畫成平面圖（section 的 name＝兩段畫風名稱），
  kicker＝h1 下面的小字、nav_title＝選單標題、lead_after＝選單後面的段落；圖仍是 800×800，同時寫 any_size=True 用它的縮圖
- copy＝這頁自己的 cta_title／cta_text／cta_more／save_hint／after_save；save_html＝整段取代「怎麼存圖」；more_only＝「更多」只列這幾頁
- sections 的 noun（alt 開頭）、cls（class）、sizes（srcset 用）、lead_sizes（這區第一張特別大時用）；wishes 可省略
- poems＝圖上詩句的出處表（放在 wish_groups 前面）；alt_tail＝alt 的句尾，{} 換成圖上的字
- wish_groups 可以是 list（好幾段）；句子寫成 (英文, 中文) 時只複製英文；how＝句子前面的 HTML
"""
import functools
import html as h
import os

from PIL import Image

import ab_mark
from line_claim import claim_url
from parts import HOME, LINE_ICON, LINE_URL, line_btn, qr_desk, trust_line
from topics import LINE_CTA, TOPIC_BY_SLUG, TOPICS, iter_images

R = "../"  # 主題頁在 /zaoan/<slug>/，回網站根目錄
SITE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


NAV_PX = 240  # rooms 頁平面圖選單的小圖邊長


def has_img(topic, f):
    """範例圖檔存在才放上頁面（還沒生圖的頁面先上文字，避免破圖）。"""
    return os.path.exists(os.path.join(SITE_DIR, topic["slug"], "img", f + ".webp"))


def images_of(topic):
    """iter_images 但只留已經有圖檔的。"""
    return [x for x in iter_images(topic) if has_img(topic, x[1])]


def missing_images(topic):
    return [x[1] for x in iter_images(topic) if not has_img(topic, x[1])]


def esc(s):
    return h.escape(s, quote=True)


@functools.lru_cache(None)
def size_of(slug, f, folder="img"):
    with Image.open(os.path.join(SITE_DIR, slug, folder, f + ".webp")) as im:
        return im.size


def any_size(topic):
    return bool(topic.get("visual", {}).get("any_size"))


def ensure_thumbs(topic):
    """any_size 的頁：每張圖補一張頁面顯示用的縮圖 thumb/<檔名>.webp（直式 600 寬、橫式 1200 寬）；已經有就不重做。"""
    if not any_size(topic):
        return
    d = os.path.join(SITE_DIR, topic["slug"])
    os.makedirs(os.path.join(d, "thumb"), exist_ok=True)
    for _, f, *_ in images_of(topic):
        out = os.path.join(d, "thumb", f + ".webp")
        if os.path.exists(out):
            continue
        with Image.open(os.path.join(d, "img", f + ".webp")) as im:
            w = 1200 if im.width > im.height else 600
            im.convert("RGB").resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(out, "WEBP", quality=80, method=6)
    if topic["visual"].get("rooms"):  # 平面圖選單的小圖：每個展間的第一張
        os.makedirs(os.path.join(d, "nav"), exist_ok=True)
        for s in topic["sections"]:
            f = s.get("nav_img", s["images"][0][0])
            out = os.path.join(d, "nav", f + ".webp")
            if has_img(topic, f) and not os.path.exists(out):
                with Image.open(os.path.join(d, "img", f + ".webp")) as im:
                    im.convert("RGB").resize((NAV_PX, NAV_PX), Image.LANCZOS).save(out, "WEBP", quality=78, method=6)


def alt_of(topic, desc, text, f=None, noun=None):
    if topic.get("alt_tail"):  # 這頁自己的 alt 句尾，{}＝圖上的字（第一個空白換成逗號）
        return f"{noun}：{desc}" + topic["alt_tail"].format(text.replace(" ", "，", 1))
    if noun:
        return f"{noun}：{desc}" + ("" if f in topic.get("no_text", ()) else f"，圖上寫著「{text}」")
    return f"{topic['crumb']}範例：{desc}，寫著「{text.replace(' ', '　')}」"


def first_image(topic):
    """(圖檔所在 slug, 檔名, 圖上文字, 描述)；這頁還沒有圖時借上層頁（parent）的第一張。"""
    imgs = images_of(topic)
    if not imgs and topic.get("parent"):
        return first_image(TOPIC_BY_SLUG[topic["parent"]])
    sec, f, t, s, d, k = (imgs or list(iter_images(topic)))[0]
    return topic["slug"], f, t, d


# 2026-12-21 起每張範例圖下方的連結＝「加 LINE 就送你這張圖」（line_claim.py）；原本的「另做一張X圖」與 PIC_NOUN 已移除
def pic_line(topic, f, t):
    """範例圖下方的領圖連結（比主 CTA 低一階的文字連結）：連到這張圖專屬的 oaMessage 網址，加好友後按送出，LINE 機器人就把這張圖傳給他。
    兩段各自 inline-block：手機斷成兩行（逗號藏起來），電腦一行。
    data-ga-loc 放在 <a> 本身 → add_friend_click location＝per-image；data-img＝圖檔名（GA image_name、長按提示換按鈕都讀它）。
    放在 <figure> 外面，不混進圖說（圖片搜尋看 figcaption）。"""
    return (f'<a class="pic-line" href="{claim_url(topic["slug"], f, t)}" rel="noopener" data-ga-loc="per-image" data-img="{f}">'
            f'<span>加 LINE 好友<i>，</i></span><span><b>送你這張圖</b></span></a>')


def pic(topic, f, t, d, eager=False, sec=None, lead=False):
    if any_size(topic):
        sizes = sec["lead_sizes"] if lead and sec.get("lead_sizes") else sec["sizes"]
        w, ht = size_of(topic["slug"], f)
        tw = size_of(topic["slug"], f, "thumb")[0]
        cap = topic.get("captions", {}).get(f, t)
        tg = topic.get("tags", {}).get(f)  # 選填：(class, 字)，圖說後面的小標籤（桌布頁：適合鎖定畫面／主畫面）
        tg = f' <span class="pic-tag {tg[0]}">{esc(tg[1])}</span>' if tg else ""
        if topic.get("tip", {}).get(f):  # 選填：淺色桌布的提醒，連到下面改時鐘顏色的說明
            tg += f' <a class="pic-tip" href="#clock">{esc(topic["tip"][f])}</a>'
        pid = f' id="pic-{f}"' if topic.get("poems") else ""  # 詩句出處那一區點了會跳到圖
        return (f'<div class="pic"{pid}><figure><img src="img/{f}.webp" srcset="thumb/{f}.webp {tw}w, img/{f}.webp {w}w" sizes="{sizes}" '
                f'width="{w}" height="{ht}" loading="lazy" decoding="async" alt="{esc(alt_of(topic, d, t, f, sec["noun"]))}">'
                f'<figcaption>{esc(cap)}{tg}</figcaption></figure>{pic_line(topic, f, t)}</div>')
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<div class="pic"><figure><img src="img/{f}.webp" width="800" height="800" {load} decoding="async" '
            f'alt="{esc(alt_of(topic, d, t))}"><figcaption>「{esc(t.replace(" ", "　"))}」</figcaption></figure>'
            f'{pic_line(topic, f, t)}</div>')


def wishes(lines, h3="可以複製的祝福語"):
    if isinstance(lines[0], tuple):  # (英文, 中文意思)：只複製英文
        lis = "\n".join(
            f'        <li><span class="wish-text"><span class="wish-en" lang="en">{esc(en)}</span> <span class="wish-zh">{esc(zh)}</span></span>'
            f'<button type="button" class="copy-btn" data-copy="{esc(en)}" aria-label="複製這句：{esc(en)}">複製</button></li>'
            for en, zh in lines)
    else:
        lis = "\n".join(
            f'        <li><span class="wish-text">{esc(w)}</span>'
            f'<button type="button" class="copy-btn" data-copy="{esc(w)}" aria-label="複製這句：{esc(w)}">複製</button></li>'
            for w in lines)
    return f'''    <div class="wish-box">
      <h3>{esc(h3)}</h3>
      <ul class="wish-list">
{lis}
      </ul>
    </div>'''


def wish_groups_of(topic):
    w = topic.get("wish_groups") or []
    return w if isinstance(w, list) else [w]


def wish_section(topic):
    """純文字祝福語段落（第三批）：wish_groups＝dict(id, h2, intro, groups=[(對象, [句子…])])，放在圖區之後。"""
    out = ""
    for w in wish_groups_of(topic):
        boxes = "\n".join(wishes(lines, h3) for h3, lines in w["groups"])
        out += f'''  <section id="{w["id"]}">
    <h2>{esc(w["h2"])}</h2>
    <p>{w["intro"]}</p>
{w.get("how", "")}{boxes}
  </section>
'''
    return out


def poems(topic):
    """圖上的詩句出自哪裡（多畫風早安圖）：poems＝dict(id, h2, intro, rows=[(圖檔名, 詩句, 出處[, 補充說明])])；點詩句跳到那張圖。沒有就不輸出。"""
    z = topic.get("poems")
    if not z:
        return ""
    wide = ' class="has-note"'  # 有補充說明的那格放寬（冬天問候圖的「狸奴」）
    lis = "\n".join(f'      <li{wide if note else ''}><a href="#pic-{f}">{esc(line)}</a><span>{esc(src)}{"<br>" + esc(note[0]) if note else ""}</span></li>' for f, line, src, *note in z["rows"])
    return f'''  <section id="{z["id"]}">
    <h2>{esc(z["h2"])}</h2>
    <p>{z["intro"]}</p>
    <ul class="poem-list">
{lis}
    </ul>
  </section>
'''


def cta(topic, where):
    more = ("" if topic["slug"] == "generator" else
            f'\n    <p class="cta-more"><a href="{R}generator/">長輩圖產生器：怎麼做一張打上名字的圖 →</a></p>')
    c = topic.get("copy", {})
    if "cta_more" in c:
        more = f'\n    <p class="cta-more">{c["cta_more"]}</p>' if c["cta_more"] else ""
    text = c.get("cta_text", "在 LINE 點選單、打上「阿嬤」「美華姊」這樣的稱呼，幾秒鐘就做好。加好友先送 5 張，不用綁卡、不用下載 App。")
    # data-ga-loc → add_friend_click 的 location（cta-top／cta-bottom；頁面由 page 參數區分）
    return f'''  <div class="topic-cta" data-ga-loc="cta-{where}" id="cta-{where}">
    <p class="cta-title">{c.get("cta_title", LINE_CTA)}</p>
    <p>{text}</p>
    <div class="cta-act">{line_btn("加好友・免費做 5 張", "xl")}{qr_desk(R)}</div>
    {trust_line()}{more}
  </div>
'''


# 第一個圖區上方的小提示：來存圖的人在動手存之前就看到「按圖下方的連結，加 LINE 就送你這張圖」
SAVE_HINT = f'''    <p class="save-hint" data-ga-loc="save-hint"><b>喜歡哪一張？</b>按圖下方的「加 LINE 好友，送你這張圖」，在 LINE 按一下送出，圖就送到你的 LINE。<br>
      想在圖上寫「媽媽」「阿嬤」？<a class="hint-line" href="{LINE_URL}" rel="noopener">加 LINE 免費做 5 張 →</a></p>
'''


def after_save(topic):
    """長按／右鍵範例圖時的送圖提示：由頁尾 script 搬到被長按那張圖所在那一排的下方（橫跨整排），
    按鈕 href／data-img 與縮圖換成那一張（從同一張卡片的 .pic-line 抄，不在 JS 另組網址）。每次長按都更新。
    預設內容＝這頁第一張圖（隱藏中，script 沒跑時也不會是壞連結）。文案寫在靜態 HTML，子集字型才收得到字。"""
    imgs = images_of(topic)
    if not imgs:
        return ""
    sec, f, t, _, d, _ = imgs[0]
    folder, (w, ht), alt = "img", (800, 800), alt_of(topic, d, t)
    if any_size(topic):
        folder, (w, ht), alt = "thumb", size_of(topic["slug"], f, "thumb"), "你選的那張圖"
    text = topic.get("copy", {}).get("after_save", "加 LINE 好友、按一下送出，這張圖就直接送到你的 LINE，還能免費做 5 張寫上家人名字的。不用綁卡。")
    return f'''  <div class="after-save" id="after-save" data-ga-loc="after-save" hidden>
    <img class="as-thumb" src="{folder}/{f}.webp" width="{w}" height="{ht}" loading="lazy" decoding="async" alt="{esc(alt)}">
    <p class="as-title">這張圖送你</p>
    <p>{text}</p>
    <a class="btn-line" href="{claim_url(topic["slug"], f, t)}" rel="noopener" data-img="{f}">{LINE_ICON}<span>加 LINE 領這張圖</span></a>
  </div>
'''


# 觀微閣導流測試（2026-12-29，負責人同意）：只放元旦與過年六頁，放在頁尾加好友 CTA 之後，不搶早安圖王自己的按鈕。
# GUANWEI_LINE＝LINE 後台（觀微閣帳號）為「早安圖王」建的加好友追蹤網址，後台才分得出從這裡來的新好友；
# 空字串＝整塊不輸出。不要填官網那條 lin.ee/ueernl6，會和官網來的人混在一起。
GUANWEI_LINE = "https://lin.ee/U6znl52"
GUANWEI_SLUGS = ("new-year", "chinese-new-year", "cny-eve", "cny-day1", "caishen", "kaigong")


def guanwei(topic):
    """GA4：cross_promo_view（區塊過半進入畫面，每次開頁記一次）、cross_promo_click；都帶 promo 與 page。
    lin.ee 不在 add_friend_click 的選擇器內，早安圖王自己的加好友數字不受影響。"""
    if not GUANWEI_LINE or topic["slug"] not in GUANWEI_SLUGS:
        return ""
    return f'''  <aside class="guanwei" id="guanwei" aria-labelledby="guanwei-title">
    <p class="gw-tag">同公司的另一個服務：觀微閣</p>
    <h2 id="guanwei-title"><span>2027 感情運勢，</span><span>想看看嗎？</span></h2>
    <p>觀微閣的「北辰老師」是 AI 命理師，不是真人。加 LINE 好友、填好生日，再打「<b>我 2027 年的感情運勢</b>」就能問。新朋友免費問 5 次，不用綁卡。</p>
    <a class="gw-btn" href="{esc(GUANWEI_LINE)}" rel="noopener">加觀微閣 LINE，免費問</a>
    <p class="gw-note">這是另一個 LINE 帳號，和早安圖王的點數分開。命理內容僅供參考。</p>
  </aside>
  <script>
  (function () {{
    var box = document.getElementById('guanwei');
    function send(name) {{
      if (window.gtag) gtag('event', name, {{promo: 'guanwei', page: location.pathname, transport_type: 'beacon'}});
    }}
    box.querySelector('.gw-btn').addEventListener('click', function () {{ send('cross_promo_click'); }});
    if (!window.IntersectionObserver) return;
    var io = new IntersectionObserver(function (es) {{
      if (!es.some(function (e) {{ return e.isIntersecting; }})) return;
      io.disconnect();
      send('cross_promo_view');
    }}, {{threshold: 0.5}});
    io.observe(box);
  }})();
  </script>
'''


def biz(topic):
    """公司、店家賀圖小區塊（2027-01-01，測有多少人需要）：topic["biz"]＝dict(img 示範用的那張圖, demo 示範圖檔名, alt, h2, text=[…], btn, caption)；沒有就不輸出。
    按鈕＝那張圖的領圖連結，機器人認得；點擊照常記 add_friend_click（location＝biz-sign），另外多記一個 biz_sign_click。"""
    z = topic.get("biz")
    if not z:
        return ""
    t = next(x[2] for x in images_of(topic) if x[1] == z["img"])
    with Image.open(os.path.join(SITE_DIR, topic["slug"], z["demo"])) as im:
        w, h = im.size
    ps = "\n      ".join(f"<p>{x}</p>" for x in z["text"])
    return f'''  <section id="biz" class="biz">
    <figure><img src="{z["demo"]}" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{esc(z["alt"])}"><figcaption>{esc(z["caption"])}</figcaption></figure>
    <div>
      <h2>{esc(z["h2"])}</h2>
      {ps}
      <a class="btn-line" href="{claim_url(topic["slug"], z["img"], t)}" rel="noopener" data-ga-loc="biz-sign" data-img="{z["img"]}">{LINE_ICON}<span>{esc(z["btn"])}</span></a>
    </div>
  </section>
  <script>
  document.querySelector('#biz .btn-line').addEventListener('click', function () {{
    if (window.gtag) gtag('event', 'biz_sign_click', {{page: location.pathname, image_name: this.getAttribute('data-img'), transport_type: 'beacon'}});
  }});
  // 手機上這顆按鈕出現時，把右下角的浮動按鈕收起來，才不會蓋住（浮動按鈕在頁尾，這時還沒讀到，所以每次現找）
  if (window.IntersectionObserver) new IntersectionObserver(function (e) {{
    var f = document.querySelector('.float-cta');
    if (f) f.style.visibility = e[e.length - 1].isIntersecting ? 'hidden' : '';
  }}).observe(document.querySelector('#biz .btn-line'));
  </script>
'''


def faq(topic):
    items = []
    for i, (q, ans) in enumerate(topic["faq"]):
        ps = "".join(f"<p>{a}</p>" for a in ans)
        items.append(f'      <details{" open" if i == 0 else ""}>\n        <summary>{q}</summary>\n'
                     f'        <div class="ans">{ps}</div>\n      </details>')
    return '  <section id="faq">\n    <h2>常見問題</h2>\n    <div class="faq">\n' + "\n".join(items) + "\n    </div>\n  </section>\n"


def rel_card(t, prefix):
    src_slug, f, txt, d = first_image(t)
    folder, size = "img", 'width="800" height="800"'
    if any_size(t):  # 直式圖：用縮圖、裁成方形卡片
        ensure_thumbs(t)  # 首頁比主題頁先產生，縮圖可能還沒做
        folder, (w, ht) = "thumb", size_of(src_slug, f, "thumb")
        size = f'width="{w}" height="{ht}" style="object-fit:cover"'
    return (f'<a class="rel-card" href="{prefix}{t["slug"]}/"><img src="{prefix}{src_slug}/{folder}/{f}.webp" {size} '
            f'loading="lazy" decoding="async" alt="{esc(t["short"])}範例圖"><span>{t["emoji"]} {esc(t["short"])}</span></a>')


def related(topic):
    cards = "\n      ".join(rel_card(TOPIC_BY_SLUG[s], R) for s in topic["related"])
    others = [TOPIC_BY_SLUG[s] for s in topic.get("more_extra", [])]  # 獨立頁（SOLO_TOPICS）不會自動列出，要列的主題頁自己指定
    if topic.get("more_only"):
        others = [TOPIC_BY_SLUG[s] for s in topic["more_only"]]
    else:
        others += [t for t in TOPICS if t["slug"] not in topic["related"] and t["slug"] != topic["slug"]]
    more = "、".join(f'<a href="{R}{t["slug"]}/">{esc(t["short"])}</a>' for t in others)
    return f'''  <section id="related">
    <h2>相關主題</h2>
    <div class="rel-grid">
      {cards}
    </div>
    <p class="rel-more">更多：{more}；<a href="{HOME}">早安圖王首頁</a>、<a href="{R}pricing.html">價目與退款</a></p>
  </section>
'''


SAVE = '''  <section id="save">
    <h2>怎麼存圖、傳給親友</h2>
    <ol class="flow">
      <li>手指<b>按住圖片不放</b>（長按）。</li>
      <li>iPhone 選「<b>加入「照片」</b>」，Android 選「<b>下載圖片</b>」，圖就存到手機相簿了。</li>
      <li>打開 LINE 聊天室，點相片圖示，選剛剛存的圖傳出去。</li>
    </ol>
    <p class="note-free">這頁的範例圖都是早安圖王用 AI 做的，可以存圖分享給親友。更簡單的方法：按圖下方的「<b>加 LINE 好友，送你這張圖</b>」，在 LINE 按一下送出，圖就直接送到你的 LINE 聊天室，按住圖片就能轉傳。</p>
  </section>
'''


def extra_generator():
    rows = [
        ("要不要安裝", "要從 App Store／Google Play 下載", "不用，用瀏覽器打開網站", "不用，加 LINE 好友就能用"),
        ("怎麼做", "選背景圖，自己打字、調字型和位置", "選背景圖，自己打字", "點選單選主題、打上名字，AI 畫好整張圖"),
        ("圖上加名字", "可以，自己排版", "可以，自己排版", "可以，AI 直接寫進圖裡"),
        ("背景圖", "App 內建圖庫，數量多", "依網站而定", "每次由 AI 重新畫，不會和別人一模一樣"),
        ("費用", "多數免費，可能有廣告或付費進階功能", "多數免費", "加好友送 5 張，之後每張 NT$5～10"),
        ("等多久", "馬上", "馬上", "幾秒鐘"),
        ("要注意", "選可信任的 App，留意權限和廣告", "要自己存圖，再傳到 LINE", "前 5 張後要付費；字的位置不能自己調"),
        ("適合誰", "會操作 App、想自己慢慢排版的人", "用電腦、想快速加字的人", "不想學排版、想在 LINE 直接收圖轉傳的長輩"),
    ]
    head = "<tr><th>比較</th><th>長輩圖 App</th><th>線上長輩圖產生器（網頁）</th><th>早安圖王（LINE）</th></tr>"
    labels = ["長輩圖 App", "線上產生器", "早安圖王"]
    body = "\n".join(
        f'          <tr><th>{r[0]}</th>' + "".join(
            f'<td data-label="{labels[i]}"{" class=\"us\"" if i == 2 else ""}>{c}</td>' for i, c in enumerate(r[1:])) + "</tr>"
        for r in rows)
    return f'''  <section id="compare">
    <h2>長輩圖 App、線上工具、早安圖王比較</h2>
    <p>三種方法都能做長輩圖，各有適合的人。下面是一般情況的比較，各 App 和網站的功能不同，以實際為準。</p>
    <div class="table-wrap stack cmp">
      <table>
        <thead>{head}</thead>
        <tbody>
{body}
        </tbody>
      </table>
    </div>
  </section>

  <section id="how">
    <h2>用早安圖王做長輩圖：三個步驟</h2>
    <ol class="flow">
      <li><b>加 LINE 好友</b>：點下面的綠色按鈕，或在 LINE 搜尋 ID <b>@tuwang</b>。加入就送 5 點免費。</li>
      <li><b>點選單選主題</b>：聊天室下方有早安、晚安、生日、節慶圖、祝賀圖、神佛加持，點一下再選風格。</li>
      <li><b>打上名字</b>：輸入「媽媽早安」這樣的字，幾秒鐘，圖就傳到聊天室，按住圖片就能轉傳。</li>
    </ol>
    <p>也可以點「自己打字」，輸入想說的話；或傳一張自己的照片，請 AI 加上祝福字（一樣 1 點）。價格請看<a href="{R}pricing.html">價目與退款</a>。</p>
  </section>
'''


def info(topic):
    """純文字段落（習俗、日期說明）：body 裡字串→<p>，("ul", [...])→清單。"""
    out = []
    for b in topic.get("info", []):
        parts = []
        for x in b["body"]:
            if isinstance(x, tuple):
                parts.append('    <ul class="info-list">\n' + "\n".join(f"      <li>{li}</li>" for li in x[1]) + "\n    </ul>")
            else:
                parts.append(f"    <p>{x}</p>")
        out.append(f'  <section id="{b["id"]}">\n    <h2>{esc(b["h2"])}</h2>\n' + "\n".join(parts) + "\n  </section>\n")
    return "".join(out)


def h2_html(topic, h2):
    """rooms 頁的展間標題不在詞中間斷行（word-break: keep-all），「的」後面給一個可以斷的地方；h2_wbr＝這頁另外指定在哪些字後面也能斷。"""
    v, h = topic.get("visual", {}), esc(h2)
    if not v.get("rooms"):
        return h
    for w in ("的", *v.get("h2_wbr", ())):
        h = h.replace(w, w + "<wbr>")
    return h


def og_of(topic, base):
    """分享預覽圖：有 visual.hero_pic 的頁用自己那張（800×800 的 jpg），其他頁回 None＝全站共用那張。"""
    v = topic.get("visual", {})
    own = v.get("og")  # (檔名, 寬, 高, 圖檔名)：另外做好的 1200×630，alt 用那張圖的；有第 5 格就用第 5 格（拼圖用）
    f = own[3] if own else v.get("hero_pic")
    if not f or not has_img(topic, f):
        return None
    s, (_, t, _, d, *_) = next((s, x) for s in topic["sections"] for x in s["images"] if x[0] == f)
    if own:
        return f'{base}{topic["slug"]}/{own[0]}', own[1], own[2], esc(own[4] if len(own) > 4 else alt_of(topic, d, t, f, s["noun"]))
    return f'{base}{topic["slug"]}/img/{f}.jpg', 800, 800, esc(alt_of(topic, d, t, f, s["noun"]))


def room_head(topic):
    """rooms 頁的頁首：大標題、小字、第一段、平面圖選單（一格一個展間，底色＝那間的牆色）、後面的段落。"""
    cells = []
    for s in topic["sections"]:
        f = s.get("nav_img", s["images"][0][0])
        img = (f'<img src="nav/{f}.webp" width="{NAV_PX}" height="{NAV_PX}" decoding="async" alt="{esc("".join(s["name"]))}" aria-hidden="true">'
               if has_img(topic, f) else "")
        name = "".join(f"<span>{esc(x)}</span>" for x in s["name"])
        cells.append(f'      <li class="{s["cls"].split()[-1]}"><a href="#{s["id"]}">{img}<b>{name}</b></a></li>')
    v = topic["visual"]
    after = "\n  ".join(f'<p class="lead-after">{p}</p>' for p in v["lead_after"])
    hero = ""
    if v.get("hero_pic"):  # 頁首掛一張代表圖（也當分享預覽圖），按了跳到它的展間；手機用 thumb，和展間裡是同一個檔
        s, (f, t, _, d, *_) = next((s, x) for s in topic["sections"] for x in s["images"] if x[0] == v["hero_pic"])
        hero = (f'\n  <a class="hall-hero" href="#{s["id"]}"><img src="img/{f}.webp" srcset="thumb/{f}.webp {size_of(topic["slug"], f, "thumb")[0]}w, img/{f}.webp {size_of(topic["slug"], f)[0]}w" '
                f'sizes="(max-width: 860px) 88vw, 480px" width="800" height="800" fetchpriority="high" decoding="async" alt="{esc(alt_of(topic, d, t, f, s["noun"]))}"></a>')
    if v.get("hero_pics"):  # 封面放好幾張（多畫風早安圖），每張跳到自己那一區
        cells4 = []
        for f4 in v["hero_pics"]:
            s, (f, t, _, d, *_) = next((s, x) for s in topic["sections"] for x in s["images"] if x[0] == f4)
            cells4.append(f'<a href="#{s["id"]}"><img src="thumb/{f}.webp" width="600" height="600" fetchpriority="high" decoding="async" alt="{esc(alt_of(topic, d, t, f, s["noun"]))}"></a>')
        hero = '\n  <div class="cover-pics">' + "".join(cells4) + "</div>"
    return (f'<h1>{topic.get("h1_html") or esc(topic["h1"])}</h1>\n  <p class="kicker">{esc(v["kicker"])}</p>{hero}\n  '
            + "\n  ".join(f'<p class="lead">{p}</p>' for p in topic["lead"])
            + f'\n  <nav class="hall-plan" aria-labelledby="plan-title">\n    <p id="plan-title">{esc(v["nav_title"])}</p>\n    <ul>\n'
            + "\n".join(cells) + f'\n    </ul>\n  </nav>\n  {after}')


def children(slug):
    return [t for t in TOPICS if t.get("parent") == slug]


def extra_cny(topic):
    def day(a, link):
        return f'<a href="{R}{link}/">{a}</a>' if link else a
    rows = "\n".join(f'          <tr><th>{day(a, rest[0] if rest else None)}</th><td data-label="日期">{b}</td><td data-label="習俗">{c}</td></tr>'
                     for a, b, c, *rest in topic["schedule"])
    subs = "".join(f'<li><a href="{R}{t["slug"]}/">{t["emoji"]} {esc(t["short"])}</a></li>' for t in children(topic["slug"]))
    return f'''  <section id="dates">
    <h2>2027 過年日期一覽</h2>
    <div class="table-wrap dates">
      <table>
        <thead><tr><th>日子</th><th>國曆日期</th><th>習俗</th></tr></thead>
        <tbody>
{rows}
        </tbody>
      </table>
    </div>
    <p>初五迎財神可以傳<a href="{R}caishen/">初五迎財神圖片</a>，或<a href="{R}deity/#caishen">財神早安圖</a>。實際放假日以行政院人事行政總處公告為準。</p>
    <p>2 月 20 日（星期六）是元宵節，要找圖請看<a href="{R}yuanxiao/">元宵節祝福圖</a>。</p>
  </section>

  <section id="days">
    <h2>過年每一天的祝福圖</h2>
    <p>除夕、初一、初五、開工，每一天都有專屬的祝福圖和祝福語：</p>
    <ul class="topic-jump">{subs}</ul>
  </section>
'''


def render(topic):
    secs = topic["sections"]
    jump = "".join(f'<li><a href="#{s["id"]}">{esc(s["h2"])}</a></li>'
                   for s in topic.get("info", []) + secs + wish_groups_of(topic))
    par = TOPIC_BY_SLUG.get(topic.get("parent"))
    mid = (f'<a href="{R}{par["slug"]}/">{esc(par["crumb"])}</a><span aria-hidden="true">›</span>' if par else "")
    back = (f'\n  <p class="back-hub">← 回到<a href="{R}{par["slug"]}/">{esc(par["short"])}</a>（過年每一天的祝福圖、日期一覽）</p>' if par else "")
    lead = "\n  ".join(f"<p>{p}</p>" for p in topic["lead"])
    visual = topic.get("visual", {})
    hero = (f'<div class="almanac-hero"><img src="{esc(visual["hero"])}" width="1536" height="512" '
            'fetchpriority="high" decoding="async" alt="晨光中的水彩陽台花園，綠繡眼停在欄杆上，遠方是青山與村落">'
            if visual.get("hero") else "")
    if visual.get("hero_size"):  # 自己的 hero：<picture> 手機換另一張裁切
        mf, mw, mh = visual["hero_mobile"]
        w, ht = visual["hero_size"]
        hero = (f'<div class="{visual["hero_class"]}"><picture><source media="(max-width: 720px)" srcset="{mf}" width="{mw}" height="{mh}">'
                f'<img src="{visual["hero"]}" width="{w}" height="{ht}" fetchpriority="high" decoding="async" alt="{esc(visual["hero_alt"])}"></picture>'
                f'<div class="hero-words">{visual.get("hero_sub", "")}')
    hero_end = ('<svg class="morning-sun" aria-hidden="true" viewBox="0 0 80 80" fill="none">'
                '<circle cx="40" cy="40" r="15" fill="#FFD36B"/>'
                '<path d="M40 4v10m0 52v10M4 40h10m52 0h10M14 14l7 7m38 38 7 7M14 66l7-7m38-38 7-7" '
                'stroke="#F4BB4F" stroke-width="5" stroke-linecap="round"/></svg></div>' if hero else "")
    if visual.get("hero_size"):
        hero_end = "</div></div>"
    hint = topic.get("copy", {}).get("save_hint", SAVE_HINT)
    page_head = f'''{hero}<h1>{topic.get("h1_html") or esc(topic["h1"])}</h1>{hero_end}
  {lead}
  <ul class="topic-jump">{jump}</ul>{back}'''
    if visual.get("rooms"):
        page_head = room_head(topic)
    out = [f'''<main id="main" class="subpage topic" data-slug="{topic["slug"]}">
<div class="wrap">
  <nav class="crumbs" aria-label="麵包屑"><a href="{HOME}">早安圖王</a><span aria-hidden="true">›</span>{mid}<span aria-current="page">{esc(topic["crumb"])}</span></nav>
</div>
<div class="wrap page-head">
  {page_head}
</div>

<div class="wrap doc wide">
''']
    if topic["slug"] == "chinese-new-year":
        out.append(extra_cny(topic))
    out.append(info(topic))
    first = True
    for i, s in enumerate(secs):
        pics = "\n      ".join(pic(topic, f, t, d, eager=(first and j == 0 and not visual), sec=s, lead=j == 0)
                               for j, (f, t, _, d, *_) in enumerate(x for x in s["images"] if has_img(topic, x[0])))
        first = False
        cls = f' class="{s["cls"]}"' if s.get("cls") else ""
        trust = "" if any_size(topic) and i else "\n      " + trust_line("tl-grid")
        box = wishes(s["wishes"]) + "\n" if s.get("wishes") else ""
        out.append(f'''  <section id="{s["id"]}"{cls}>
    <h2>{h2_html(topic, s["h2"])}</h2>
    <p>{s["intro"]}</p>
{hint if i == 0 else ""}    <div class="pic-grid">
      {pics}{trust}
    </div>
{box}  </section>
''')
        if i == 0:
            out.append(cta(topic, "top"))
    out.append(biz(topic))
    out.append(poems(topic))
    out.append(wish_section(topic))
    out.append(after_save(topic))
    if topic["slug"] == "generator":
        out.append(extra_generator())
    out.append(topic.get("save_html", SAVE))
    out.append(cta(topic, "bottom"))
    out.append(guanwei(topic))
    out.append(faq(topic))
    out.append(related(topic))
    out.append('''</div>
</main>
<script>
// 複製祝福語：先用 Clipboard API，LINE 內建瀏覽器等不支援時退回 execCommand
document.addEventListener('click', function (e) {
  var b = e.target.closest && e.target.closest('.copy-btn');
  if (!b) return;
  var t = b.getAttribute('data-copy');
  function done() {
    b.textContent = '已複製 ✓'; b.classList.add('ok');
    setTimeout(function () { b.textContent = '複製'; b.classList.remove('ok'); }, 2000);
  }
  function fallback() {
    var ta = document.createElement('textarea');
    ta.value = t; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.opacity = '0';
    document.body.appendChild(ta); ta.select();
    try { if (document.execCommand('copy')) done(); } catch (_) {}
    document.body.removeChild(ta);
  }
  if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(t).then(done, fallback);
  else fallback();
});
// 存圖意圖：範例圖被右鍵（contextmenu，含 Android 長按）或手指按住不動 0.4 秒（iOS 長按不會觸發 contextmenu）
// → GA4 事件 image_save_intent（每張圖每次瀏覽只送一次）；送圖提示 #after-save 每次長按都換成那一張、搬到那一排下方。
// 不擋原生長按選單：不 preventDefault、不用 -webkit-touch-callout:none、不蓋透明層
(function () {
  var imgs = document.querySelectorAll('.pic img');
  var main = document.getElementById('main');
  var slug = main ? main.getAttribute('data-slug') || '' : '';
  var box = document.getElementById('after-save');
  var btn = box && box.querySelector('a.btn-line');
  var thumb = box && box.querySelector('.as-thumb');
  var sent = {}, timer = null, sx = 0, sy = 0;
  function showBox(img) {
    var card = img.closest('.pic'), grid = img.closest('.pic-grid');
    var link = card && card.querySelector('a.pic-line');
    if (!box || !btn || !grid || !link) return;
    btn.setAttribute('href', link.getAttribute('href'));
    btn.setAttribute('data-img', link.getAttribute('data-img') || '');
    if (thumb) { thumb.src = img.currentSrc || img.src; thumb.alt = img.alt; }
    // 插在這張圖那一排的最後一張後面（提示橫跨整排），其他圖的順序不變；先略過提示自己再算同一排
    var top = card.getBoundingClientRect().top, last = card, n = card.nextElementSibling;
    while (n) {
      if (n === box) { n = n.nextElementSibling; continue; }
      if (!n.classList.contains('pic') || Math.abs(n.getBoundingClientRect().top - top) > 2) break;
      last = n; n = n.nextElementSibling;
    }
    // 提示原本在這張圖上方時，搬走會讓圖往上跳 → 捲回去，讓手指下的圖留在原位
    var before = card.getBoundingClientRect().top;
    if (last.nextElementSibling !== box) grid.insertBefore(box, last.nextElementSibling);
    box.hidden = false;
    var shift = card.getBoundingClientRect().top - before;
    // html 有 scroll-behavior: smooth，這裡要瞬間捲（instant），不能有動畫；舊瀏覽器不認 instant 就退回 auto
    if (Math.abs(shift) > 1) {
      try { window.scrollBy({top: shift, left: 0, behavior: 'instant'}); } catch (_) { window.scrollBy(0, shift); }
    }
  }
  function intent(img, method) {
    var n = Array.prototype.indexOf.call(imgs, img) + 1;
    if (!n) return;
    showBox(img);
    if (sent[n]) return;
    sent[n] = 1;
    var m = (img.getAttribute('src') || '').match(/([\\w-]+)\\.webp$/);
    if (window.gtag) gtag('event', 'image_save_intent', {
      page_slug: slug, image_index: n, image_name: m ? m[1] : '', method: method, transport_type: 'beacon'
    });
  }
  function picImg(e) { return e.target && e.target.closest ? e.target.closest('.pic img') : null; }
  document.addEventListener('contextmenu', function (e) { var img = picImg(e); if (img) intent(img, 'contextmenu'); });
  document.addEventListener('touchstart', function (e) {
    clearTimeout(timer);
    var img = picImg(e);
    if (!img || e.touches.length !== 1) return;
    sx = e.touches[0].clientX; sy = e.touches[0].clientY;
    timer = setTimeout(function () { intent(img, 'longpress'); }, 400);
  }, {passive: true});
  document.addEventListener('touchmove', function (e) {
    var t = e.touches[0];
    if (t && (Math.abs(t.clientX - sx) > 10 || Math.abs(t.clientY - sy) > 10)) clearTimeout(timer);
  }, {passive: true});
  document.addEventListener('touchend', function () { clearTimeout(timer); }, {passive: true});
  document.addEventListener('touchcancel', function () { clearTimeout(timer); }, {passive: true});
})();
</script>
''')
    out.append(ab_mark.script(topic, images_of(topic)))
    return "".join(out)


HOT_FIRST = ["new-year", "chinese-new-year", "cny-art", "cold-art", "valentine", "womens-day", "qingming", "mothers-day", "dragon-boat", "birthday-art", "morning-art", "christmas"]  # 首頁主打：排在「熱門主題」最前面（節日過了就換），其餘照 topics.py 的順序


def hot_topics():
    """首頁「熱門主題」區塊：只放主頁；過年子頁（有 parent）由過年頁連出，不上首頁。"""
    tops = [TOPIC_BY_SLUG[s] for s in HOT_FIRST] + [t for t in TOPICS if not t.get("parent") and t["slug"] not in HOT_FIRST]
    cards = "\n      ".join(rel_card(t, "") for t in tops)
    return f'''  <section class="sec" id="topics">
    <div class="sec-head">
      <div class="sec-eyebrow">熱門主題</div>
      <h2 class="sec-title">元旦、過年、生日……<br><span class="red">當季祝福圖</span>先看看</h2>
      <p class="sec-sub">節慶、早安、晚安、生日都有，每個主題十幾到五十多張範例圖，還有可以直接複製的祝福語；喜歡哪一張，加 LINE 好友就送你。</p>
    </div>
    <div class="rel-grid hot">
      {cards}
    </div>
  </section>
'''


def image_urls(topic, base):
    return [f"{base}{topic['slug']}/img/{f}.webp" for _, f, *_ in images_of(topic)]
