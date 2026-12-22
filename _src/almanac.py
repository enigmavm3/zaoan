"""農民曆早安圖印字：插畫（_src/almanac_art/<檔名>.webp，只有手寫標題）＋程式印日期、農曆、宜忌、提醒、祝福。

  python _src/almanac.py                              # 全部重印到 almanac/img/
  python _src/almanac.py --from 2026-12-23 --to 2026-12-31   # 只印這段日期（不含不寫日期的）
  python _src/almanac.py --only almanac-any-01 --out <資料夾>
  python _src/almanac.py --list                       # 只列出每天會印的內容（核對用）

- 宜忌、沖煞、節氣一律由 lunar_python 算，用 TW 對照表逐詞轉正體；表裡沒有的詞直接報錯，不會印出簡體或猜的字。
- 新增一批：DATED 加日期、把插畫放進 almanac_art/，重跑。
"""
import argparse, base64, datetime, html, io, os

from lunar_python import Solar
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(HERE, "almanac_art")
OUT = os.path.join(os.path.dirname(HERE), "almanac", "img")

# 配色（樣張定稿後也是官網插畫風格的基準）
C = dict(blue="#02348F", orange="#E2450C", cream="#FFFBEF", ink="#4A3222",
         line_tan="#E3C48F", line_red="#D98C76", line_blue="#8FB6D3",
         yi="#4B8B3B", ji="#C8372D", chong="#7A7672", wood="#F3D9A4", wood_line="#C89A56", sun="#F5B335")

# lunar_python 的用詞 → 正體（逐詞人工核對）
TW = dict(p.split(":") for p in """
祭祀:祭祀 祈福:祈福 求嗣:求嗣 开光:開光 塑绘:塑繪 斋醮:齋醮 沐浴:沐浴 雕刻:雕刻 出行:出行 理发:理髮 嫁娶:嫁娶 订盟:訂盟
纳采:納采 冠笄:冠笄 入学:入學 会亲友:會親友 进人口:進人口 赴任:赴任 分居:分居 探病:探病 治病:治病 入宅:入宅 移徙:移徙
安床:安床 安门:安門 安香:安香 出火:出火 作灶:作灶 开市:開市 交易:交易 立券:立券 纳财:納財 置产:置產 动土:動土 修造:修造
竖柱:豎柱 上梁:上樑 盖屋:蓋屋 起基:起基 合脊:合脊 拆卸:拆卸 破屋:破屋 坏垣:壞垣 补垣:補垣 塞穴:塞穴 扫舍:掃舍 解除:解除
造桥:造橋 造船:造船 造庙:造廟 造仓:造倉 造车器:造車器 安机械:安機械 安碓磑:安碓磑 掘井:掘井 开池:開池 放水:放水 开厕:開廁
栽种:栽種 伐木:伐木 作梁:作樑 架马:架馬 开柱眼:開柱眼 捕捉:捕捉 畋猎:畋獵 结网:結網 经络:經絡 纳畜:納畜 造畜稠:造畜稠
教牛马:教牛馬 平治道涂:平治道塗 馀事勿取:餘事勿取
安葬:安葬 入殓:入殮 破土:破土 行丧:行喪 移柩:移柩 启钻:啟鑽 修坟:修墳 立碑:立碑 除服:除服 成服:成服 开生坟:開生墳
""".split())
FUNERAL = set("安葬 入殮 破土 行喪 移柩 啟鑽 修墳 立碑 除服 成服 開生墳".split())  # 不放上圖
LAST = "餘事勿取"
# 日常看得懂的排前面；挑好後仍照當天清單的原順序印
FAMILIAR = ("祭祀 祈福 嫁娶 出行 入宅 開市 理髮 會親友 納財 掃舍 移徙 交易 沐浴 動土 入學 治病 探病 訂盟 安床 栽種 破屋 壞垣 "
            "開光 修造 置產 安門 作灶 求嗣 納采 立券 蓋屋 掘井 造橋 伐木 赴任 進人口 平治道塗").split()
ZODIAC = dict(zip("鼠牛虎兔龙蛇马羊猴鸡狗猪", "鼠牛虎兔龍蛇馬羊猴雞狗豬"))
SHA = dict(zip("东南西北", "東南西北"))
MONTH = {"正": "正", "冬": "十一", "腊": "十二"}
JIEQI = dict(p.split(":") for p in """冬至:冬至 小寒:小寒 大寒:大寒 立春:立春 雨水:雨水 惊蛰:驚蟄 春分:春分 清明:清明 谷雨:穀雨 立夏:立夏
小满:小滿 芒种:芒種 夏至:夏至 小暑:小暑 大暑:大暑 立秋:立秋 处暑:處暑 白露:白露 秋分:秋分 寒露:寒露 霜降:霜降 立冬:立冬 小雪:小雪 大雪:大雪""".split())


def pick(words, n):
    """從當天清單挑最多 n 項：去掉喪葬詞，常見的優先，「餘事勿取」一定保留在最後。回 (挑中的, 是否有省略)。"""
    full = [TW[w] for w in words]
    ok = [w for w in full if w not in FUNERAL and w != LAST]
    room = n - (LAST in full)
    rank = sorted(ok, key=lambda w: FAMILIAR.index(w) if w in FAMILIAR else 99)[:room]
    out = [w for w in ok if w in rank] + ([LAST] if LAST in full else [])
    return out, len(out) < len(full)


def day_info(d):
    lu = Solar.fromYmd(d.year, d.month, d.day).getLunar()
    m = lu.getMonthInChinese()
    leap, m = ("閏", m[1:]) if m.startswith("闰") else ("", m)
    yi, cut1 = pick(lu.getDayYi(), 4)
    ji, cut2 = pick(lu.getDayJi(), 3)
    jq = lu.getJieQi()
    return dict(date=f"{d.year}年{d.month}月{d.day}日｜星期{'一二三四五六日'[d.weekday()]}",
                lunar=f"農曆{leap}{MONTH.get(m, m)}月{lu.getDayInChinese()}", jieqi=JIEQI[jq] if jq else "",
                yi=yi, ji=ji, chong=ZODIAC[lu.getDayChongShengXiao()], sha=SHA[lu.getDaySha()],
                note=("節錄，" if cut1 or cut2 else "") + "農民曆為民俗參考")


# 底部祝福不要和插畫上的標題重複同一句
# 日期: (提醒（\n 換行，每行最多 8 字）, 底部祝福, 日期膠囊中心 x, y)
DATED = {
    "2026-12-23": ("早晚溫差大，\n出門多帶\n一件外套", "願您今天順心又溫暖！", 206, 226),
    "2026-12-24": ("天黑得早，\n開車騎車\n慢慢來", "祝您全家溫馨團圓！", 206, 226),
    "2026-12-25": ("歡聚吃大餐，\n記得多吃\n幾口青菜", "願您笑聲滿屋、幸福滿滿！", 594, 250),
    "2026-12-26": ("放假也別\n睡太晚，出門\n曬曬太陽", "吃飽睡好，輕鬆過一天！", 206, 264),
    "2026-12-27": ("海邊風大，\n外套帽子\n都帶著", "看看風景，心情就開闊！", 594, 226),
    "2026-12-28": ("新的一週，\n早餐吃飽\n再出門", "笑著出門，好運相隨！", 206, 226),
    "2026-12-29": ("出門走走，\n穿雙好走\n的鞋", "天天有笑容，步步有精神！", 594, 264),
    "2026-12-30": ("忙了一年，\n泡杯熱茶\n歇一會兒", "年底辛苦了，祝您好運到！", 206, 254),
    "2026-12-31": ("跨年人潮多，\n早點出門\n注意安全", "謝謝這一年，明年更好！", 594, 262),
    "2027-01-01": ("新年第一天，\n打通電話\n問候家人", "2027 年，祝您福氣滿滿！", 594, 180),
    "2027-01-02": ("放假在家，\n煮頓熱的\n一起吃", "家人在身邊，就是幸福！", 594, 234),
    "2027-01-03": ("記得喝水，\n坐久了起來\n動一動", "好心情，好福氣！", 206, 242),
    "2027-01-04": ("上班前看看，\n鑰匙手機\n都帶了嗎", "新的一年，得心應手！", 206, 44),
    "2027-01-05": ("小寒到了，\n脖子和腳\n要顧暖", "天冷心暖，身體安康！", 206, 274),
}
# 檔名: ([(圓標, 提醒)…], 底部祝福)
ANY = {
    "almanac-any-01": ([("暖", "早晚添件外套，別著涼"), ("水", "起床喝杯溫開水"), ("走", "有空出門散散步")], "願您今天好事不斷！"),
    "almanac-any-02": ([("茶", "約老朋友喝杯熱茶"), ("走", "坐久了起來走一走"), ("食", "三餐定時，慢慢吃")], "有好朋友，日子就香甜！"),
    "almanac-any-03": ([("安", "騎車記得戴安全帽"), ("水", "水壺帶著，隨時喝"), ("曬", "帽子戴好，曬曬太陽")], "出門走走，好運跟著來！"),
    "almanac-any-04": ([("慢", "地上濕滑，慢慢走"), ("傘", "包包裡放把小雨傘"), ("鞋", "穿雙好走的鞋出門")], "願您今天心情晴朗！"),
    "almanac-any-05": ([("花", "家裡擺盆花，看了開心"), ("話", "打通電話問候家人"), ("樂", "找件喜歡的事來做")], "送您一束花，笑一個！"),
    "almanac-any-06": ([("睡", "今晚早點上床休息"), ("鬆", "肩膀放鬆，深呼吸"), ("水", "口渴前就先喝水")], "祝您睡得香、吃得好！"),
}


def _uri(path, mime):
    return f"data:{mime};base64," + base64.b64encode(open(path, "rb").read()).decode()


def _font(w):
    from fonts import _ttf_path
    return _uri(_ttf_path(f"sans-{w}", f"Noto+Sans+TC:wght@{w}"), "font/ttf")


CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{width:800px;height:800px;position:relative;overflow:hidden;font-family:N;font-weight:700;color:%(ink)s;line-height:1}
.art{position:absolute;inset:0;width:800px;height:800px;object-fit:cover}
.pill{position:absolute;transform:translate(-50%%,-50%%);white-space:nowrap;font-size:28px;padding:11px 22px 13px;border-radius:40px;
 background:%(cream)sF2;border:2.5px solid %(line_tan)s;box-shadow:0 2px 6px #0002}
.cards{position:absolute;left:18px;right:18px;top:492px;height:234px;display:flex;gap:12px}
.card{background:%(cream)sF5;border-radius:26px;border:3px solid;box-shadow:0 3px 9px #0003}
.lun{flex:1;border-color:%(line_red)s;padding:14px 16px 0 18px}
.tip{width:276px;border-color:%(line_blue)s;color:%(blue)s;padding:14px 12px 0;text-align:center}
.wide{flex:1;border-color:%(line_blue)s;padding:14px 26px 0}
h2{font-weight:900;font-size:32px;padding-bottom:11px;margin-bottom:10px;border-bottom:2px solid}
.lun h2{border-color:%(line_red)s88}.lun h2 b{color:%(orange)s;font-weight:900}
.tip h2,.wide h2{border-color:%(line_blue)s99;color:%(blue)s;text-align:center}
.tip p{font-size:29px;line-height:1.42;white-space:pre-line}
.row{display:flex;align-items:center;gap:11px;height:42px;font-size:29px;white-space:nowrap}
.row i{flex:none;font-style:normal;font-weight:900;font-size:25px;width:38px;height:38px;border-radius:50%%;color:#fff;display:grid;place-items:center;padding-bottom:3px}
.note{font-size:24px;line-height:32px;color:#7B5F49;text-align:right;white-space:nowrap}
.wide .row{height:49px;font-size:34px;gap:16px;justify-content:flex-start;width:max-content}.wide .rows{width:max-content;margin:auto}
.wide .row i{width:44px;height:44px;font-size:28px}
.bless{position:absolute;left:50%%;top:735px;transform:translateX(-50%%);white-space:nowrap;font-weight:900;font-size:33px;color:%(ink)s;
 padding:9px 34px 13px;border-radius:16px;background:linear-gradient(%(cream)s,%(wood)s);border:3px solid %(wood_line)s;box-shadow:0 2px 6px #0003}
.bless b{color:%(orange)s}
""" % C


def page(name, art):
    e = html.escape
    row = lambda k, col, t: f'<div class="row"><i style="background:{col}">{k}</i><span>{e(t)}</span></div>'
    if name in ANY:
        tips, bless = ANY[name]
        cols = [C["orange"], "#3F86B5", C["yi"]]
        body = ('<div class="card wide"><h2>今日小提醒</h2><div class="rows">'
                + "".join(row(k, c, t) for (k, t), c in zip(tips, cols)) + "</div></div>")
        pill = ""
    else:
        d = datetime.date.fromisoformat(name[8:])
        tip, bless, x, y = DATED[name[8:]]
        i = day_info(d)
        jq = f'｜<b>{i["jieqi"]}</b>' if i["jieqi"] else ""
        pill = f'<div class="pill" style="left:{x}px;top:{y}px">{i["date"]}</div>'
        body = (f'<div class="card lun"><h2>{i["lunar"]}{jq}</h2>' + row("宜", C["yi"], "、".join(i["yi"]))
                + (row("忌", C["ji"], "、".join(i["ji"])) if i["ji"] else "")  # 當天忌的全是喪葬詞（例 12/29）→ 不印這行
                + row("沖", C["chong"], f'{i["chong"]}・煞{i["sha"]}')
                + f'<div class="note">{i["note"]}</div></div><div class="card tip"><h2>小提醒</h2><p>{e(tip)}</p></div>')
    return (f'<meta charset="utf-8"><style>@font-face{{font-family:N;font-weight:700;src:url({_font(700)})}}'
            f'@font-face{{font-family:N;font-weight:900;src:url({_font(900)})}}{CSS}</style>'
            f'<img class="art" src="{_uri(art, "image/webp")}">{pill}<div class="cards">{body}</div>'
            f'<div class="bless">{e(bless)}</div>')


# 印完檢查：卡片內文字不可超出卡片、膠囊與祝福不可超出畫面
OVERFLOW = """() => { const bad=[]; const chk=(el,box)=>{const r=document.createRange(); r.selectNodeContents(el); const a=r.getBoundingClientRect();
 if(a.left<box.left+6||a.right>box.right-6||a.top<box.top||a.bottom>box.bottom-2) bad.push(el.textContent)};
 document.querySelectorAll('.card').forEach(c=>c.querySelectorAll('h2,.row span,.note,p').forEach(e=>chk(e,c.getBoundingClientRect())));
 document.querySelectorAll('.pill,.bless').forEach(e=>chk(e,{left:0,right:800,top:0,bottom:800})); return bad }"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--from", dest="a"); ap.add_argument("--to", dest="b")
    ap.add_argument("--only", nargs="*"); ap.add_argument("--out", default=OUT); ap.add_argument("--list", action="store_true")
    o = ap.parse_args()
    days = [d for d in DATED if (not o.a or d >= o.a) and (not o.b or d <= o.b)]
    names = ["almanac-" + d for d in days] + ([] if o.a or o.b else list(ANY))
    if o.only:
        names = [n for n in names if n in o.only]
    if o.list:
        for d in days:
            print(d, day_info(datetime.date.fromisoformat(d)))
        return
    from playwright.sync_api import sync_playwright
    os.makedirs(o.out, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        pg = b.new_page(viewport=dict(width=800, height=800), device_scale_factor=2)
        for n in names:
            pg.set_content(page(n, os.path.join(ART, n + ".webp")))
            pg.evaluate("() => document.fonts.ready")
            bad = pg.evaluate(OVERFLOW)
            if bad:
                raise SystemExit(f"{n} 文字超出：{bad}")
            im = Image.open(io.BytesIO(pg.screenshot())).convert("RGB").resize((800, 800), Image.LANCZOS)
            f = os.path.join(o.out, n + ".webp")
            im.save(f, "WEBP", quality=84, method=6)
            print(n, os.path.getsize(f) // 1024, "KB")
        b.close()


if __name__ == "__main__":
    main()
