"""冬至賀卡「渡光」（/zaoan/card/duguang/）的圖與按鈕字型，加上冬至頁的方形大字圖 dongzhi-duguang-01。不呼叫任何生圖 API。

原圖 _src/duguang_art/duguang.webp（1122×1402，負責人的作品，原始 PNG 轉 WebP 品質 95）。重跑：python _src/make_duguang.py
- card/duguang/duguang.webp、.jpg：賀卡主圖（WebP＋JPEG 後備）
- card/duguang/og.jpg：分享預覽圖 1200×630（湯圓和船夫）
- card/duguang/btn-*.woff2：兩顆按鈕的字（改按鈕文字時一起改 BTN_TEXT；檔名含雜湊，要同步改 index.html）
- dongzhi/img/dongzhi-duguang-01.webp：方形大字圖 800×800；同名 .jpg 由 build.py 補（line_claim.ensure_jpgs）
card/duguang/index.html、shan.woff（原檔的子集字型）是手寫的靜態檔，build.py 不會產生也不會動它們。
"""
import hashlib, io, os

from fontTools import subset
from PIL import Image, ImageDraw, ImageFilter, ImageFont

import fonts

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)
CARD = os.path.join(SITE, "card", "duguang")
BTN_TEXT = "傳給親友加 LINE 免費領圖"
GOLD_TOP, GOLD_BOTTOM = (255, 240, 196), (240, 182, 92)

art = Image.open(os.path.join(HERE, "duguang_art", "duguang.webp")).convert("RGB")


def ttf(key):
    return fonts._ttf_path(key, next(f[3] for f in fonts.FACES if f[2] == key))


def card_images():
    art.save(os.path.join(CARD, "duguang.webp"), "WEBP", quality=86, method=6)
    art.save(os.path.join(CARD, "duguang.jpg"), "JPEG", quality=84, optimize=True, progressive=True)
    og = art.crop((0, 490, 1122, 1079)).resize((1200, 630), Image.LANCZOS)
    og.save(os.path.join(CARD, "og.jpg"), "JPEG", quality=86, optimize=True, progressive=True)


def button_font():
    opts = subset.Options()
    opts.flavor = "woff2"
    opts.name_IDs = ["*"]
    font = subset.load_font(ttf("serif-700"), opts)
    sub = subset.Subsetter(opts)
    sub.populate(text=BTN_TEXT)
    sub.subset(font)
    buf = io.BytesIO()
    subset.save_font(font, buf, opts)
    for f in os.listdir(CARD):
        if f.startswith("btn-"):
            os.remove(os.path.join(CARD, f))
    fn = f"btn-{hashlib.sha1(buf.getvalue()).hexdigest()[:8]}.woff2"
    open(os.path.join(CARD, fn), "wb").write(buf.getvalue())
    return fn


def shade(im, y0, y1, alpha):
    """y0（最深）→ y1（透明）的深藍漸層，讓字的底色乾淨。"""
    mask = Image.new("L", (1, im.height), 0)
    for y in range(im.height):
        t = (y - y1) / (y0 - y1)
        mask.putpixel((0, y), int(255 * alpha * min(1, max(0, t)) ** .7))
    im.paste((7, 18, 42), (0, 0), mask.resize(im.size))


def gold_line(im, text, size, cy, tracking=0, gap=0):
    """水平置中印一行金字：深色柔邊＋細描邊＋上淺下深的金色。空白用 gap 當字距。"""
    font = ImageFont.truetype(ttf("serif-900"), size)
    adv = [gap if c == " " else size + tracking for c in text]
    x = (im.width - (sum(adv) - tracking)) / 2
    mask, halo = Image.new("L", im.size, 0), Image.new("L", im.size, 0)
    for c, a in zip(text, adv):
        if c != " ":
            at = (x + size / 2, cy)
            ImageDraw.Draw(mask).text(at, c, font=font, fill=255, anchor="mm")
            ImageDraw.Draw(halo).text(at, c, font=font, fill=255, anchor="mm", stroke_width=max(3, size // 22), stroke_fill=255)
        x += a
    navy = Image.new("RGB", im.size, (4, 11, 28))
    im.paste(navy, (0, 0), halo.filter(ImageFilter.GaussianBlur(size / 10)))
    im.paste(navy, (0, 0), halo)
    top, bottom = cy - size / 2, cy + size / 2
    grad = Image.new("RGB", (1, im.height))
    for y in range(im.height):
        t = min(1, max(0, (y - top) / (bottom - top)))
        grad.putpixel((0, y), tuple(round(a + (b - a) * t) for a, b in zip(GOLD_TOP, GOLD_BOTTOM)))
    im.paste(grad.resize(im.size), (0, 0), mask)


def square():
    # 從 y=280 裁起：左上角的「冬至」書法和印章（到 y≈275）完全不進畫面
    im = art.crop((0, 280, 1122, 1402)).resize((800, 800), Image.LANCZOS)
    shade(im, 0, 300, .62)
    shade(im, 760, 560, .78)
    gold_line(im, "冬至快樂", 168, 138, tracking=14)
    gold_line(im, "日日添光 歲歲有暖", 80, 688, tracking=4, gap=36)
    im.save(os.path.join(SITE, "dongzhi", "img", "dongzhi-duguang-01.webp"), "WEBP", quality=80, method=6)


if __name__ == "__main__":
    card_images()
    print(button_font())
    square()
    for d, f in [(CARD, x) for x in sorted(os.listdir(CARD))] + [(os.path.join(SITE, "dongzhi", "img"), "dongzhi-duguang-01.webp")]:
        print(f, os.path.getsize(os.path.join(d, f)))
