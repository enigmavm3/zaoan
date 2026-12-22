"""冬至賀卡「渡光」（/zaoan/card/duguang/）的圖與按鈕字型，加上冬至頁的方形圖 dongzhi-duguang-01。不呼叫任何生圖 API。

原圖 _src/duguang_art/duguang.webp（1122×1402，負責人的作品，原始 PNG 轉 WebP 品質 95）。重跑：python _src/make_duguang.py
- card/duguang/duguang.webp、.jpg：賀卡主圖（WebP＋JPEG 後備）
- card/duguang/og.jpg：分享預覽圖 1200×630（湯圓和船夫）
- card/duguang/btn-*.woff2：兩顆按鈕的字（改按鈕文字時一起改 BTN_TEXT；檔名含雜湊，要同步改 index.html）
- dongzhi/img/dongzhi-duguang-01.webp：方形圖 800×800，由 duguang_art/duguang-square-src.webp 裁切、不加字；同名 .jpg 由 build.py 補（line_claim.ensure_jpgs）
card/duguang/index.html、shan.woff（原檔的子集字型）是手寫的靜態檔，build.py 不會產生也不會動它們。
"""
import hashlib, io, os

from fontTools import subset
from PIL import Image

import fonts

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)
CARD = os.path.join(SITE, "card", "duguang")
BTN_TEXT = "傳給親友加 LINE 免費領圖"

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


def square():
    # 負責人提供的定稿（左上「冬至」書法＋「早安圖王」印章），只裁成方形，不加任何字（2026-12-22 負責人：加字太醜）
    im = Image.open(os.path.join(HERE, "duguang_art", "duguang-square-src.webp")).convert("RGB")
    im = im.crop((0, 20, 1122, 1142)).resize((800, 800), Image.LANCZOS)
    im.save(os.path.join(SITE, "dongzhi", "img", "dongzhi-duguang-01.webp"), "WEBP", quality=88, method=6)


if __name__ == "__main__":
    card_images()
    print(button_font())
    square()
    for d, f in [(CARD, x) for x in sorted(os.listdir(CARD))] + [(os.path.join(SITE, "dongzhi", "img"), "dongzhi-duguang-01.webp")]:
        print(f, os.path.getsize(os.path.join(d, f)))
