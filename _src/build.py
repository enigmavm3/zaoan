import datetime, html as htmlmod, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from parts import *
import ab_mark
import fonts
import topic_page
from topics import TOPICS, SOLO_TOPICS, TOPIC_BY_SLUG

ALL_TOPICS = TOPICS + SOLO_TOPICS

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "")
TODAY = datetime.date.today().isoformat()

# (檔名, title, description, 麵包屑名稱, sitemap priority)
pages = [
 ("index.html", "早安圖王｜AI 早安圖、長輩圖產生器，LINE 加好友送 5 張",
  "長輩最愛的早安圖、長輩圖！在 LINE 打上家人名字，AI 幾秒鐘做好；生日、中秋、過年、神明保佑圖都有。加好友免費送 5 張，不用綁卡。",
  "首頁", "1.0"),
 ("pricing.html", "價目與退款政策｜早安圖王 AI 早安圖・長輩圖",
  "NT$10／1 點、NT$90／10 點、NT$160／20 點、NT$500／100 點（含稅），1 點做 1 張圖，付費點數效期 365 天；可用信用卡、手機支付、ATM、超商付款，信用卡與手機支付 7 日內可退款。",
  "價目與退款政策", "0.8"),
 ("terms.html", "服務條款｜早安圖王 AI 祝福圖",
  "早安圖王服務條款：服務內容、點數、付款方式與發票、退款、邀請好友贈點、使用規範、AI 生成內容與著作權、準據法與管轄。",
  "服務條款", "0.5"),
 ("privacy.html", "隱私權政策｜早安圖王 AI 祝福圖",
  "早安圖王隱私權政策：蒐集項目、利用目的、第三方服務、資料保存、您的權利與 Cookie。",
  "隱私權政策", "0.5"),
]

ORG_ID, SITE_ID = BASE + "#org", BASE + "#website"


def ld(obj):
    return ('<script type="application/ld+json">\n'
            + json.dumps({"@context": "https://schema.org", "@graph": obj}, ensure_ascii=False, indent=1)
            + '\n</script>\n')


def text_of(fragment):
    t = re.sub(r"<[^>]+>", "", fragment)
    return re.sub(r"\s+", " ", htmlmod.unescape(t)).strip()


def faq_items(body):
    items = []
    for q, a in re.findall(r"<summary>(.*?)</summary>\s*<div class=\"ans\">(.*?)</div>\s*</details>", body, re.S):
        paras = [text_of(p) for p in re.findall(r"<p>(.*?)</p>", a, re.S)]
        items.append({"@type": "Question", "name": text_of(q),
                      "acceptedAnswer": {"@type": "Answer", "text": "\n".join(paras)}})
    return items


# 2026-12-11 首頁拿掉價目區塊後不再用（JSON-LD 只描述頁面看得到的內容）；保留給日後放到 pricing.html 的 JSON-LD
def offers():
    o = [("新朋友體驗（加好友送 5 點，無使用期限）", "0"), ("單張（1 點）", "10"),
         ("10 點方案", "90"), ("20 點方案", "160"), ("100 點方案", "500")]
    return [{"@type": "Offer", "name": n, "price": p, "priceCurrency": "TWD",
             "availability": "https://schema.org/InStock", "url": BASE + "pricing.html#plans"} for n, p in o]


def jsonld_topic(t, body):
    url = BASE + t["slug"] + "/"
    trail = [("早安圖王", BASE)]
    if t.get("parent"):  # 過年子頁：早安圖王 › 過年祝福圖 › 除夕早安圖
        p = TOPIC_BY_SLUG[t["parent"]]
        trail.append((p["crumb"], BASE + p["slug"] + "/"))
    trail.append((t["crumb"], url))
    return ld([
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i, "name": n, "item": u} for i, (n, u) in enumerate(trail, 1)]},
        {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": faq_items(body)},
    ])


def jsonld_for(fn, crumb, body):
    if fn == "index.html":
        return ld([
            {"@type": "Organization", "@id": ORG_ID, "name": "艾鐸有限公司", "legalName": "艾鐸有限公司",
             "url": BASE, "logo": {"@type": "ImageObject", "url": BASE + "img/logo-512.jpg", "width": 512, "height": 512},
             "email": "contact@triplehai.com", "taxID": "62222415", "sameAs": ["https://page.line.me/tuwang", LINE_URL],
             "contactPoint": {"@type": "ContactPoint", "contactType": "customer service",
                              "email": "contact@triplehai.com", "url": LINE_URL, "availableLanguage": "zh-Hant-TW"}},
            {"@type": "WebSite", "@id": SITE_ID, "name": "早安圖王", "url": BASE, "inLanguage": "zh-Hant-TW",
             "publisher": {"@id": ORG_ID}},
            {"@type": "Service", "@id": BASE + "#service", "name": "早安圖王",
             "alternateName": ["早安圖王 AI 祝福圖", "AI 早安圖、長輩圖產生器"],
             "serviceType": "AI 早安圖、長輩圖與祝福圖生成（LINE 官方帳號）",
             "description": "在 LINE 官方帳號點選單、打上名字或想說的話，AI 幾秒鐘做好專屬早安圖、晚安圖、生日、節慶與神佛祝福圖，可直接轉傳親友。加好友免費送 5 點，1 點 = 1 張圖。",
             "url": BASE, "image": OG_IMAGE, "provider": {"@id": ORG_ID}, "brand": {"@type": "Brand", "name": "早安圖王"},
             "areaServed": {"@type": "Country", "name": "TW"}, "availableChannel": {"@type": "ServiceChannel", "serviceUrl": LINE_URL}},
            {"@type": "FAQPage", "@id": BASE + "#faq", "mainEntity": faq_items(body)},
        ])
    return ld([
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "早安圖王", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": crumb, "item": BASE + fn}]},
    ])


def picture(m):
    """<img src="img/X.jpg"> → <picture> 先給 WebP，舊瀏覽器退回 JPG。"""
    tag, src = m.group(0), m.group(1)
    webp = src[:-4] + ".webp"
    if not os.path.exists(OUT + webp):
        return tag
    return f'<picture><source srcset="{webp}" type="image/webp">{tag}</picture>'


HERO = 'img/sample-1.webp'
built = {}
for fn, title, desc, crumb, _ in pages:
    is_index = fn == "index.html"
    body = open(fn.replace('.html', '_body.html'), encoding='utf8').read()
    body = (body.replace('__LINE_BTN_FINAL__', line_btn('加好友・領 5 張免費', 'xl') + '\n        ' + trust_line())
                .replace('__TRUST_LINE__', trust_line())
                .replace('__LINE_BTN_PLAN__', line_btn('加好友後在 LINE 購買', 'block'))
                .replace('__LINE_BTN__', line_btn())
                .replace('__HOT_TOPICS__', topic_page.hot_topics()))
    if not is_index:
        body = body.replace('<main id="main">', '<main id="main" class="subpage">', 1)
    else:
        # hero 圖是 LCP：提高下載優先序
        body = body.replace('<img src="img/sample-1.jpg" alt=', '<img src="img/sample-1.jpg" fetchpriority="high" alt=', 1)
    body = re.sub(r'<img src="(img/[\w-]+\.jpg)"[^>]*>', picture, body)
    preload = (f'<link rel="preload" as="image" href="{HERO}" type="image/webp" fetchpriority="high">\n'
               if is_index and os.path.exists(OUT + HERO) else "")
    html = (head(title, desc, '' if is_index else fn, 'has-float' if is_index else '',
                 jsonld_for(fn, crumb, body), preload)
            + header(fn) + body + footer(float_cta=is_index))
    built[fn] = html

# 主題頁（/zaoan/<slug>/index.html）
for t in ALL_TOPICS:
    fn = t["slug"] + "/index.html"
    topic_page.ensure_thumbs(t)
    body = topic_page.render(t)
    visual = t.get("visual", {})
    body_class = "has-float" + (" " + visual["body_class"] if visual.get("body_class") else "")
    built[fn] = (head(t["title"], t["desc"], t["slug"] + "/", body_class, jsonld_topic(t, body), "", root="../", stylesheet=visual.get("stylesheet", ""),
                      og=topic_page.og_of(t, BASE))
                 + header(fn, root="../") + body
                 # 主題頁的浮動按鈕直接講加好友能做什麼（首頁維持原文案）
                 + footer(float_cta=True, root="../", float_text="打上名字・免費 5 張"))
    pages.append((fn, t["title"], t["desc"], t["crumb"], "0.8"))

titles = [p[1] for p in pages]
assert len(titles) == len(set(titles)), "title 重複"
# 獨立頁的字型各自切一份：多用的字不會改變既有頁共用的字型檔（檔名含雜湊，會寫進每一頁的 <head>）
used_fonts = set()
solo = {t["slug"] + "/index.html" for t in SOLO_TOPICS}
# 既有頁後來補上、用到新字的段落標 class="own-font"：共用那份不算這一段，只有這一頁自己切一份（2027-01-01 服務條款補一條；其他頁的字型檔名才不會跟著換）
no_own = lambda h: re.sub(r'<(\w+) class="own-font">[\s\S]*?</\1>', "", h)
# 既有頁多出來的新字（「婦」＝婦女節圖片的連結）：不放進共用那份，只有用到的頁多載一個幾百位元組的小字型檔
LATE = "婦"
# 共用那份原本有、現在沒有頁面用到的字：留著，不然字型檔名會換掉，A/B 測試那六頁的檔案就會跟著變（2/11 測完可以清空）
KEEP = "追思"
shared_css = fonts.build([no_own(h) for f, h in built.items() if f not in solo] + [f"<p>{KEEP}</p>"], used_fonts, skip=LATE)
late_css = "\n" + fonts.build([], used_fonts, only=LATE)
has_late = lambda h: bool(set(LATE) & fonts.page_chars([h]))
font_css = {f: fonts.build([h], used_fonts) if f in solo or no_own(h) != h else shared_css + (late_css if has_late(h) else "") for f, h in built.items()}
fonts.clean(used_fonts)


def content_part(s):
    return ab_mark.strip(s).split("<body", 1)[-1] if s else ""  # 開關 A/B 測試不算內容改變


# sitemap lastmod：只有 <body> 內容真的變了才更新日期
old_sm = open(OUT + "sitemap.xml", encoding="utf8").read() if os.path.exists(OUT + "sitemap.xml") else ""
old_dates = dict(re.findall(r"<loc>([^<]+)</loc><lastmod>([^<]+)</lastmod>", old_sm))
urls = []
for fn, title, desc, crumb, prio in pages:
    root = "../" * fn.count("/")
    html = built[fn].replace("__FONT_FACE__", font_css[fn].replace("url(fonts/", f"url({root}fonts/"))
    loc = BASE + ("" if fn == "index.html" else fn.replace("index.html", ""))
    old = open(OUT + fn, encoding="utf8").read() if os.path.exists(OUT + fn) else ""
    head_old, head_new = old.split("<body", 1)[0], html.split("<body", 1)[0]
    strip = lambda h: re.sub(r"<style>[\s\S]*?</style>", "", h)
    changed = content_part(old) != content_part(html) or strip(head_old) != strip(head_new)
    lastmod = TODAY if changed or loc not in old_dates else old_dates[loc]
    imgs = ""
    if fn.endswith("/index.html"):
        t = next(x for x in ALL_TOPICS if x["slug"] + "/index.html" == fn)
        imgs = "".join(f"<image:image><image:loc>{u}</image:loc></image:image>" for u in topic_page.image_urls(t, BASE))
    urls.append(f"  <url><loc>{loc}</loc><lastmod>{lastmod}</lastmod><priority>{prio}</priority>{imgs}</url>")
    os.makedirs(os.path.dirname(OUT + fn), exist_ok=True)
    open(OUT + fn, 'w', encoding='utf8', newline='\n').write(html)

open(OUT + "sitemap.xml", "w", encoding="utf8", newline="\n").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"'
    ' xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
    + "\n".join(urls) + "\n</urlset>\n")
# 範例圖還沒生的頁面：頁面照樣產生（不放破圖），但要提醒上線前補圖
for t in ALL_TOPICS:
    miss = topic_page.missing_images(t)
    if miss:
        print(f"WARNING 缺範例圖 {t['slug']}：{len(miss)} 張（例：{miss[0]}.webp）")
# 「加 LINE 就送你這張圖」：每張範例圖旁補同名 .jpg（LINE 機器人回圖用），再逐頁檢查領圖連結（line_claim.py）
import line_claim
n_jpg, jpg_bytes, made = line_claim.ensure_jpgs(ALL_TOPICS, OUT, topic_page.images_of)
print(f"領圖 JPG：{n_jpg} 張、共 {jpg_bytes / 1048576:.1f} MB（這次新產生 {made} 張）")
probs = [p for t in ALL_TOPICS for p in line_claim.verify(t, built[t["slug"] + "/index.html"], OUT, topic_page.images_of)]
for p in probs:
    print("ERROR 領圖連結", p)
assert not probs, "領圖連結有問題"
# 圖右下角小字的 A/B 測試：補印字版 img-m/（ab_mark.py；AB_MARK_PAGES 清空就整個關掉）
n_mark, mark_bytes, made, skips = ab_mark.ensure_marked(ALL_TOPICS, OUT, topic_page.images_of)
print(f"A/B 印字版：{n_mark} 張、共 {mark_bytes / 1048576:.1f} MB（這次新產生 {made} 張；排除 {len(skips)} 張 {' '.join(skips)}）")
probs = [p for t in ALL_TOPICS for p in ab_mark.verify(t, built[t["slug"] + "/index.html"], OUT, topic_page.images_of)]
for p in probs:
    print("ERROR A/B 印字版", p)
assert not probs, "A/B 印字版有問題"
print('ok')
