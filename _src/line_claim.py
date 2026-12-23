"""「加 LINE 就送你這張圖」（2026-12-21 負責人拍板）：每張範例圖專屬的 LINE 領圖連結＋給 LINE 機器人用的 JPG。

與後端（tuwang）的約定，兩邊要一致、不能單方面改：
- 連結：https://line.me/R/oaMessage/@tuwang/?<percent-encode 過的預填文字>
  還不是好友的人，LINE 會先請他加好友，加完進聊天室、輸入框已帶好預填文字，按送出 → 機器人回那張圖
- 預填文字：領圖：{圖上的字}（{slug}/{name}）——全形冒號與括號；圖上的字＝topics.py 原文（空白是半形）；
  slug＝主題頁資料夾名，name＝圖檔主檔名，兩者只有小寫英數與連字號
- 每張 {slug}/img/{name}.webp 旁要有同名 {name}.jpg（JPEG、800×800、品質 88、RGB；LINE 圖片訊息只收 JPEG／PNG；
  visual 有寫 any_size 的頁（聖誕桌布）不限方形，尺寸和 .webp 一樣），
  線上網址 https://triplehai.com/zaoan/{slug}/img/{name}.jpg
"""
import html as htmlmod
import os
import re
import urllib.parse

from PIL import Image

OA_BASE = "https://line.me/R/oaMessage/@tuwang/?"
NAME_RE = re.compile(r"^[a-z0-9-]+$")
TEXT_RE = re.compile(r"^領圖：(.+)（([a-z0-9-]+)/([a-z0-9-]+)）$")
SIZE, QUALITY = 800, 88


def claim_text(slug, name, text):
    assert NAME_RE.match(slug) and NAME_RE.match(name), (slug, name)
    assert text.strip(), (slug, name)
    return f"領圖：{text}（{slug}/{name}）"


def claim_url(slug, name, text):
    # quote(safe="")：空白變 %20（不用 quote_plus，否則 LINE 輸入框會出現「+」）
    return OA_BASE + urllib.parse.quote(claim_text(slug, name, text), safe="")


def ensure_jpgs(topics, site_dir, images_of):
    """主題頁用到的每張 .webp 都轉一份同名 .jpg；.jpg 已存在且比 .webp 新就跳過。回傳 (張數, 總位元組, 這次新產生的張數)。"""
    count = total = made = 0
    for t in topics:
        d = os.path.join(site_dir, t["slug"], "img")
        for _, f, *_ in images_of(t):
            webp, jpg = os.path.join(d, f + ".webp"), os.path.join(d, f + ".jpg")
            if not (os.path.exists(jpg) and os.path.getmtime(jpg) >= os.path.getmtime(webp)):
                with Image.open(webp) as im:
                    assert t.get("visual", {}).get("any_size") or im.size == (SIZE, SIZE), (webp, im.size)
                    im.convert("RGB").save(jpg, "JPEG", quality=QUALITY, optimize=True)  # baseline，不用 progressive
                made += 1
            count += 1
            total += os.path.getsize(jpg)
    return count, total, made


HREF_RE = re.compile(r'<a\b[^>]*href="(https://line\.me/R/oaMessage/[^"]*)"[^>]*>')


def verify(topic, page_html, site_dir, images_of):
    """檢查一個主題頁的所有領圖連結：decode 後格式正確、slug＝這頁、圖檔 .webp／.jpg 都在、圖上的字＝topics.py 原文、
    每張圖剛好一個 per-image 連結。回傳問題清單（空＝通過）。"""
    probs = []
    slug = topic["slug"]
    texts = {f: txt for _, f, txt, *_ in images_of(topic)}
    per_image = []
    for m in HREF_RE.finditer(page_html):
        tag, href = m.group(0), htmlmod.unescape(m.group(1))
        if not href.startswith(OA_BASE):
            probs.append(f"{slug}: 連結開頭不對 {href[:60]}")
            continue
        q = urllib.parse.unquote(href[len(OA_BASE):])
        mm = TEXT_RE.match(q)
        if not mm:
            probs.append(f"{slug}: 預填文字格式不對 {q!r}")
            continue
        txt, s, name = mm.groups()
        if s != slug:
            probs.append(f"{slug}: slug 不是這頁 {q!r}")
        if name not in texts:
            probs.append(f"{slug}: 這頁沒有這張圖 {name}")
        elif txt != texts[name]:
            probs.append(f"{slug}: 圖上的字對不上 {name}：{txt!r} ≠ {texts[name]!r}")
        for ext in ("webp", "jpg"):
            if not os.path.exists(os.path.join(site_dir, s, "img", f"{name}.{ext}")):
                probs.append(f"{slug}: 缺 {s}/img/{name}.{ext}")
        if f'data-img="{name}"' not in tag:
            probs.append(f"{slug}: {name} 的 data-img 不一致")
        if 'data-ga-loc="per-image"' in tag:
            per_image.append(name)
    if sorted(per_image) != sorted(texts):
        probs.append(f"{slug}: per-image 連結 {len(per_image)} 個，圖 {len(texts)} 張，對不上")
    return probs
