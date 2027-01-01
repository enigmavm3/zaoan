"""手機桌布兩頁（2027-01-01 起）：新年桌布、羊年手機桌布。放在 topics.py 的 SOLO_TOPICS（字型獨立切，既有頁不受影響）。
圖是直式 9:16，any_size；img/＝原尺寸、thumb/＝頁面顯示用縮圖；沒有字的圖列在 no_text，領圖文字用「2027 新年桌布 ○○」「羊年桌布 ○○」。
月曆桌布的年月日是程式印上去的（不是 AI 畫的），換月份要重新做圖。hero.webp＝電腦版頁首圖、hero-m.webp＝手機版裁切。
版面在各自資料夾的 css；兩頁共用「怎麼設成桌布」那一段。"""

WALL_TOPICS = [{'visual': {'body_class': 'wall-page wall-dawn',
             'stylesheet': 'new-year-wallpaper.css',
             'any_size': True,
             'hero': 'hero.webp',
             'hero_size': (2172, 724),
             'hero_mobile': ('hero-m.webp', 800, 1000),
             'hero_class': 'wp-hero',
             'hero_alt': '天快亮時平靜的海面，海平線透出橘光，紫藍天空掛著幾顆星星',
             'hero_sub': ''},
  'slug': 'new-year-wallpaper',
  'kind': 'festive',
  'crumb': '2027 新年桌布',
  'short': '2027 新年桌布',
  'emoji': '🌅',
  'title': '2027 新年桌布｜2027 新年快樂圖片、月曆桌布免費拿｜早安圖王',
  'desc': '想換 2027 新年手機桌布看這邊。21 張都免費，點圖下面按鈕、在 LINE 按一下送出，原尺寸的圖就送到你的 LINE。有寫字的 7 張、1 月和 2 月月曆桌布 6 張，加上 8 張沒有字的圖，挑一張就能換。',
  'h1': '2027 新年桌布',
  'h1_html': '<span class="y">2027</span><span class="t">新年桌布</span>',
  'lead': ['21 張直式桌布都在這裡，全部免費拿。有寫字的、1 月和 2 月月曆、沒有字的圖通通有。', '喜歡哪一張，按圖下面的「加 LINE 好友，送你這張圖」，接著在 LINE 按一下送出，原尺寸的圖就會送到自己的 LINE，不用錢。不會換的話，往下滑看<a href="#save">怎麼設成桌布</a>。'],
  'no_text': {'cal-feb-lantern',
              'cal-feb-plum',
              'cal-feb-tulip',
              'cal-jan-cat',
              'cal-jan-snow',
              'cal-jan-tea',
              'plain-camellia',
              'plain-cat',
              'plain-citrus',
              'plain-cloudsea',
              'plain-fireworks',
              'plain-skylantern',
              'plain-snowpeak',
              'plain-sunrise'},
  'captions': {'words-foil': '紅紙浮雕梅花燙金字',
               'words-cute': '棕熊白兔柴犬雪地',
               'cal-jan-cat': '綠底白貓背影',
               'plain-skylantern': '深藍夜空升天燈',
               'words-cream': '奶油粉牆白花瓶',
               'plain-cloudsea': '清晨高山雲海',
               'plain-camellia': '黑陶瓶插紅茶花',
               'plain-snowpeak': '薄霧湖畔雪山倒影',
               'words-balloon': '金色鋁箔數字氣球',
               'words-sparkler': '仙女棒火光寫字',
               'words-neon': '深綠磚牆粉紅霓虹',
               'words-type': '深綠底幾何色塊字',
               'cal-feb-lantern': '木桌三盞紅燈籠',
               'cal-jan-snow': '雪地亮燈小木屋',
               'cal-feb-plum': '梅花枝上兩隻綠鳥',
               'cal-jan-tea': '磚橘底熱茶橘子',
               'cal-feb-tulip': '玻璃瓶粉橘鬱金香',
               'plain-sunrise': '海邊日出霧狀海浪',
               'plain-cat': '紅底橘貓小狗睡覺',
               'plain-fireworks': '海灣夜空三色煙火',
               'plain-citrus': '金黃底橘子米糕'},
  'tip': {'words-cream': '淺底圖，時鐘看不清可改深色', 'cal-feb-tulip': '淺底圖，時鐘看不清可改深色'},
  'tags': {'words-foil': ('lock', '適合鎖定畫面'),
           'words-cute': ('lock', '適合鎖定畫面'),
           'cal-jan-cat': ('lock', '適合鎖定畫面'),
           'words-cream': ('lock', '適合鎖定畫面'),
           'plain-cloudsea': ('home', '適合當主畫面'),
           'plain-camellia': ('home', '適合當主畫面'),
           'plain-snowpeak': ('home', '適合當主畫面'),
           'words-balloon': ('lock', '適合鎖定畫面'),
           'words-sparkler': ('lock', '適合鎖定畫面'),
           'words-neon': ('lock', '適合鎖定畫面'),
           'words-type': ('lock', '適合鎖定畫面'),
           'cal-feb-lantern': ('lock', '適合鎖定畫面'),
           'cal-jan-snow': ('lock', '適合鎖定畫面'),
           'cal-feb-plum': ('lock', '適合鎖定畫面'),
           'cal-jan-tea': ('lock', '適合鎖定畫面'),
           'cal-feb-tulip': ('lock', '適合鎖定畫面'),
           'plain-sunrise': ('home', '適合當主畫面')},
  'sections': [{'id': 'pick',
                'cls': 'wp-pick',
                'noun': '2027 新年桌布',
                'sizes': '(max-width: 720px) 46vw, 280px',
                'h2': '先看這 8\xa0張，三種風格都有',
                'intro': '趕時間想快速挑的人先看這 8 張，有紅底梅花、白貓月曆，也有天燈和雲海。想找有字的、月曆或沒有字的，往下都有。',
                'images': [('words-foil', '2027 新年快樂', '', '深紅色紙面上，左右兩側伸出金色浮雕梅花枝，中央排著燙金字樣。', 'codex:wallpaper'),
                           ('words-cute', '2027 新年快樂', '', '藍紫背景，棕熊白兔柴犬戴派對帽共圍紅圍巾坐雪地瞇眼笑，上方有米白圓字。', 'codex:wallpaper'),
                           ('cal-jan-cat', '2027 新年桌布 綠底白貓背影', '', '綠色底面上半部排著月曆，下方有一隻圍著紅色圍巾的白貓背對著坐。', 'codex:wallpaper'),
                           ('plain-skylantern', '2027 新年桌布 深藍夜空升天燈', '', '深藍夜色中，十幾盞橘、金、粉色發亮天燈從山谷升起，下方有河與一排小燈。', 'codex:wallpaper'),
                           ('words-cream', '2027', '', '明亮的淡奶油粉牆面有玫瑰金色數字，下方石台擺著插單枝淡粉花的白花瓶。', 'codex:wallpaper'),
                           ('plain-cloudsea', '2027 新年桌布 清晨高山雲海', '', '前景是大樹黑色影子，後方白雲鋪滿山間露出藍色山頭，天邊帶金色與粉紅。', 'codex:wallpaper'),
                           ('plain-camellia', '2027 新年桌布 黑陶瓶插紅茶花', '', '木架上擺著黑色陶瓶，裡頭一枝紅茶花開了三朵並有兩個花苞，背景深橄欖綠牆。', 'codex:wallpaper'),
                           ('plain-snowpeak', '2027 新年桌布 薄霧湖畔雪山倒影', '', '天剛亮時粉紅山頂的雪山倒映在前方湖面，湖岸立著幾棵樹並飄著一層薄霧。', 'codex:wallpaper')]},
               {'id': 'words',
                'cls': 'wp-words',
                'noun': '2027 新年桌布',
                'sizes': '(max-width: 720px) 46vw, 280px',
                'h2': '2027 新年快樂有字桌布',
                'intro': '這區寫著「2027」或「2027 新年快樂」，適合想一眼就有過年氣氛的人。建議放鎖定畫面，才不會被 App 圖示擋住。',
                'images': [('words-balloon', '2027', '', '灰粉紅牆面之前，四個金色鋁箔氣球排成兩排數字，地面散著米色與橘紅小氣球。', 'codex:wallpaper'),
                           ('words-sparkler', '2027', '', '空中以仙女棒光軌寫出數字並帶小火花，背景為深藍夜色，底下是帶點雪的芒草地。', 'codex:wallpaper'),
                           ('words-neon', '2027 新年快樂', '', '深綠磚牆掛著發亮的粉紅霓虹燈字，下方有霓虹燈梅花枝，地面映出燈光倒影。', 'codex:wallpaper'),
                           ('words-type', '2027', '', '上下兩排大數字以黃色大圓及米白、藍、橘紅色塊組合，配在深綠色背景上。', 'codex:wallpaper')]},
               {'id': 'calendar',
                'cls': 'wp-calendar',
                'noun': '2027 月曆桌布',
                'sizes': '(max-width: 720px) 46vw, 280px',
                'h2': '2027\xa0年 1\xa0月、2\xa0月月曆桌布',
                'intro': '1 月和 2 月都有，週末和放假日會標不同顏色，國定假日另外畫圓圈，很適合愛看連假的人放鎖定畫面。',
                'images': [('cal-feb-lantern', '2027 新年桌布 木桌三盞紅燈籠', '', '底部木桌有三個紅燈籠和左右兩盆結滿果實的金桔，上方是月曆，背景大紅色。', 'codex:wallpaper'),
                           ('cal-jan-snow', '2027 新年桌布 雪地亮燈小木屋', '', '下方雪地裡亮燈小木屋煙囪冒煙，旁有積雪的樹，上方為深藍夜色與月曆。', 'codex:wallpaper'),
                           ('cal-feb-plum', '2027 新年桌布 梅花枝上兩隻綠鳥', '', '灰粉紅底色上半部是月曆，下方一枝梅花上停著兩隻靠在一起的綠色小鳥。', 'codex:wallpaper'),
                           ('cal-jan-tea', '2027 新年桌布 磚橘底熱茶橘子', '', '磚橘色背景上半部是月曆，下方木盤擺著白茶壺、冒煙熱茶與三顆橘子。', 'codex:wallpaper'),
                           ('cal-feb-tulip', '2027 新年桌布 玻璃瓶粉橘鬱金香', '', '淡粉牆與桌面之上，上半部排著月曆，下方小玻璃花瓶插著五朵粉橘鬱金香。', 'codex:wallpaper')]},
               {'id': 'plain',
                'cls': 'wp-plain',
                'noun': '新年手機桌布',
                'sizes': '(max-width: 720px) 46vw, 280px',
                'h2': '乾淨沒有字的純圖桌布',
                'intro': '這裡的日出、煙火、橘子和貓狗都是早安圖王用 AI 做的，不是拍的照片。圖上完全沒有字，適合放主畫面，App 圖示看得清楚。',
                'images': [('plain-sunrise', '2027 新年桌布 海邊日出霧狀海浪', '', '前景有數塊黑色礁石與像霧般的海浪，遠處太陽剛碰海平線，天空呈橘紫色漸層。', 'codex:wallpaper'),
                           ('plain-cat', '2027 新年桌布 紅底橘貓小狗睡覺', '', '紅底前，橘貓與咖白小狗貼臉窩在黃毛線毯睡覺，前面有一碗橘子和冒煙茶壺。', 'codex:wallpaper'),
                           ('plain-fireworks', '2027 新年桌布 海灣夜空三色煙火', '', '夜晚海灣上空開著三朵煙火，左粉、中金、右紫，火光映在水面，遠岸有一排小燈。', 'codex:wallpaper'),
                           ('plain-citrus', '2027 新年桌布 金黃底橘子米糕', '', '金黃背景前，深紅圓盤堆著橘子，旁有綁紅緞帶的米糕，後方立著兩個無字紅包。', 'codex:wallpaper')]}],
  'copy': {'cta_title': '想做打上名字的祝福圖？加好友先送 5\xa0張',
           'cta_text': '這不是桌布，是另外做來傳給親友的方形祝福圖。在 LINE 點選單選主題、打上名字，幾秒就做好。新朋友加好友送 5 張，不用綁卡也不用下載 App。',
           'cta_more': '',
           'after_save': '網頁上存的圖可能是縮小的預覽版。按按鈕加 LINE 好友再點送出，直接免費拿這張原尺寸的圖，送到你的 LINE。',
           'save_hint': '    <p class="save-hint" data-ga-loc="save-hint"><b>按圖下面的「加 LINE 好友，送你這張圖」，在 LINE 按一下送出，原尺寸的圖就會傳過來。</b><br>\n      一次送一張，喜歡幾張就按幾次，都不用錢。</p>\n'},
  'save_html': '  <section class="wp-next">\n'
               '    <p>想找可愛小羊圖案的話，另一頁有免費的<a href="../goat-wallpaper/">羊年手機桌布</a>。</p>\n'
               '  </section>\n'
               '  <section id="save">\n'
               '    <h2>拿到圖後如何設成手機桌布</h2>\n'
               '    <div class="wp-steps">\n'
               '      <div><h3>先把桌布存到手機</h3>\n'
               '        <ol class="flow">\n'
               '          <li>在這頁按圖下面「加 LINE 好友，送你這張圖」，到 LINE 後按「送出」。</li>\n'
               '          <li>在 LINE 聊天室點開收到的那張圖，把圖片存到手機裡。</li>\n'
               '          <li>找不到存圖的話，回聊天室點右上方選單，點「照片．影片」再按「選擇」，勾那張圖存到裝置。</li>\n'
               '          <li>存好後，iPhone 在「相簿」App，Android 在相簿裡的 LINE 資料夾。</li>\n'
               '        </ol></div>\n'
               '      <div><h3>iPhone 設定步驟</h3>\n'
               '        <ol class="flow">\n'
               '          <li>打開手機「設定」，往下找到並點「背景圖片」。</li>\n'
               '          <li>點「加入新的背景圖片」，選「照片」，挑剛剛存好的圖。</li>\n'
               '          <li>用兩根手指縮放、移動，把主角調到自己喜歡的位置。</li>\n'
               '          <li>按「加入」，再選「設為背景圖片組合」，鎖定畫面和主畫面就一起換好。</li>\n'
               '        </ol></div>\n'
               '      <div><h3>Android 換桌布</h3>\n'
               '        <p class="wp-brand">三星</p>\n'
               '        <ol class="flow">\n'
               '          <li>打開相簿點開那張圖，按右上角三個點的選單，選「設定為桌布」。</li>\n'
               '          <li>決定要放「鎖定螢幕」、「主螢幕」或兩個都放，按「完成」就好。</li>\n'
               '        </ol>\n'
               '        <p class="wp-brand">Pixel</p>\n'
               '        <ol class="flow">\n'
               '          <li>在主畫面空白處長按，接著點選「桌布和樣式」。</li>\n'
               '          <li>點「變更桌布」，再選要換「鎖定畫面」或「主畫面」。</li>\n'
               '          <li>按「選擇相片」挑出剛剛存好的那張桌布。</li>\n'
               '          <li>按下「預覽」看一下效果，沒問題就點「套用」。</li>\n'
               '        </ol></div>\n'
               '    </div>\n'
               '    <div class="wp-clock" id="clock">\n'
               '      <h3>時鐘看不清楚可以這樣改</h3>\n'
               '      <p>底色淺的圖，白色時鐘可能看不清楚。iPhone 按住鎖定畫面，點「自訂」、點時間就能改樣子。Pixel（Android 16 以上）按住主畫面空白處，點「桌布和樣式」，滑到「螢幕鎖定」再往上滑，點「時鐘」、選「顏色」，按「套用」。其他牌子 Android '
               '在鎖定螢幕設定找，名稱會不太一樣。</p>\n'
               '    </div>\n'
               '    <p class="wp-note">每支手機的型號和系統版本不同，畫面上按鈕的名稱和位置可能會稍微不一樣。</p>\n'
               '  </section>\n',
  'faq': [('2027 新年桌布免費嗎？要付錢嗎？', ['全部免費，不用花錢。看到喜歡的圖，按下面的「加 LINE 好友，送你這張圖」，在 LINE 按一下送出就會拿到原尺寸。', '一次送一張，想收幾張就按幾次，而且不會扣掉新朋友送的 5 張免費做圖。']),
          ('新年桌布放鎖定畫面還是主畫面好？', ['有寫字的和月曆款放鎖定畫面最好，沒有字的風景和花則兩邊都適合。', '月曆與祝福字放主畫面容易被 App 圖示擋到，看時間順便看日期放在鎖定畫面最剛好；無字風景和花比較乾淨，當主畫面也不會影響找 App。']),
          ('新年桌布尺寸多大？設上去會被裁掉嗎？', ['這頁桌布都是 9:16 直式、936×1664 像素，較長的手機螢幕左右會稍微裁到一點點，但不影響主角。', '做圖時已把重點放在中間偏下，上方留給時鐘、下方留給按鈕，設定時也能用兩指縮放移動調整。']),
          ('在 LINE 開網頁長按不能存圖如何領？', ['不用換瀏覽器，直接按圖下面的「加 LINE 好友，送你這張圖」，再到 LINE 按一下送出，就會收到原尺寸的圖。', '從 LINE 裡點開網頁時，長按圖片不一定會出現存圖選項；就算存得到，也可能是縮小的預覽圖，當桌布會比較糊。']),
          ('2027 年 1 月和 2 月有哪些放假日？',
           ['1月1日（星期五）是元旦，春節連假從2月4日（星期四）放到2月10日（星期三），2月5日除夕、2月6日大年初一，2月9日和10日補假。', '2月28日（星期日）是和平紀念日，3月1日（星期一）補假，所以2月27日到3月1日連休三天。這些是政府機關放假日，公司行號可能不太一樣。']),
          ('桌布可以傳給親友或拿去賣嗎？', ['傳給親友一起用沒問題，但不能拿去賣或做商業用途。', '這些桌布提供個人、非商業使用，自己換桌布、分享給家人朋友都可以，詳細規定可以看<a href="../terms.html">服務條款</a>。']),
          ('可以在新年桌布上加上自己的名字嗎？', ['這頁的桌布不行，都是先做好的圖，沒辦法直接改字。', '如果想做打上名字的祝福圖傳給親友，可以在早安圖王的 LINE 選主題另外做方形圖，新朋友送 5 張免費做圖。'])],
  'related': ['new-year', 'goat-wallpaper', 'chinese-new-year', 'christmas-wallpaper'],
  'more_only': ['cny-art', 'morning', 'weekday', 'almanac', 'birthday', 'good-night']},
 {'visual': {'body_class': 'wall-page wall-goat',
             'stylesheet': 'goat-wallpaper.css',
             'any_size': True,
             'hero': 'hero.webp',
             'hero_size': (2172, 724),
             'hero_mobile': ('hero-m.webp', 800, 1000),
             'hero_class': 'wp-hero',
             'hero_alt': '大紅色背景與紅色山坡上，幾隻白色羊毛氈小羊有的走動、有的趴睡',
             'hero_sub': ''},
  'slug': 'goat-wallpaper',
  'kind': 'festive',
  'crumb': '羊年手機桌布',
  'short': '羊年手機桌布',
  'emoji': '🐑',
  'title': '羊年手機桌布 18 張｜2027 羊年圖片、可愛羊年圖案｜早安圖王',
  'desc': '早安圖王推出 18 張 2027 免費羊年桌布，包含沒有字的 10 張和有寫祝福字的 8 張，從可愛小羊到有設計感的羊年圖騰都有。喜歡哪一張就點圖下方按鈕，進 LINE 按一下送出，原尺寸圖片免費送到你的 LINE。',
  'h1': '羊年手機桌布',
  'h1_html': '羊年<wbr>手機桌布',
  'lead': ['想幫手機換張應景的羊年背景嗎？這裡收了 18 張羊年直式桌布，有寫祝福字的，也有 10 張沒有字的。',
           '不會換桌布沒關係，往下滑就能看<a href="#save">怎麼設成桌布</a>。挑好想要的圖，按圖下面的「加 LINE 好友，送你這張圖」，在 LINE 按一下送出，不用錢就能在自己的 LINE 收到原尺寸的圖。'],
  'no_text': {'plain-plum', 'plain-wool', 'plain-gold', 'plain-floral', 'plain-stack', 'plain-medallion', 'plain-moon', 'plain-papercut', 'plain-lantern', 'plain-cloud'},
  'captions': {'words-facai': '抱金元寶的小羊',
               'plain-lantern': '咬紅燈籠的小羊',
               'plain-papercut': '剪紙白羊配牡丹',
               'words-fu': '紅蝴蝶結茶花小羊',
               'plain-floral': '台灣花布三隻小羊',
               'words-newyear': '靠在一起看煙火',
               'plain-cloud': '趴雲上睡覺的小羊',
               'plain-stack': '三隻圓小羊疊羅漢',
               'plain-wool': '捲捲羊毛裡的小羊',
               'words-sanyang': '老海報風草坡山羊',
               'plain-gold': '紅色圓台金羊雕像',
               'plain-moon': '滿月前的山羊剪影',
               'plain-medallion': '紅金色圓形羊圖騰',
               'plain-plum': '梅花紅日白山羊',
               'words-pingan': '不織布羊媽媽小羊',
               'words-dayun': '大紅底躍起金山羊',
               'words-jiyang': '玉蘭花與綠雲白羊',
               'words-xiqi': '跳起來大笑的小羊'},
  'tip': {'plain-floral': '淺底圖，時鐘看不清可改深色', 'plain-plum': '淺底圖，時鐘看不清可改深色'},
  'tags': {'words-facai': ('lock', '適合鎖定畫面'),
           'words-fu': ('lock', '適合鎖定畫面'),
           'plain-floral': ('home', '適合當主畫面'),
           'words-newyear': ('lock', '適合鎖定畫面'),
           'words-sanyang': ('lock', '適合鎖定畫面'),
           'words-pingan': ('lock', '適合鎖定畫面'),
           'words-dayun': ('lock', '適合鎖定畫面'),
           'words-jiyang': ('lock', '適合鎖定畫面'),
           'words-xiqi': ('lock', '適合鎖定畫面')},
  'sections': [{'id': 'pick',
                'cls': 'wp-pick',
                'noun': '羊年手機桌布',
                'sizes': '(max-width: 720px) 46vw, 280px',
                'h2': '先逛逛這 4\xa0張不同風格的羊',
                'intro': '還沒想法的人先看這 4 張，抱金元寶、提紅燈籠、剪紙和大福字都擺好了。可愛的、有設計感的、有祝福字的，往下都有。',
                'images': [('words-facai', '恭喜發財', '', '大紅底色中央，穿紅背心的胖小羊笑著抱住大金元寶，旁邊散落幾枚金幣。', 'codex:wallpaper'),
                           ('plain-lantern', '羊年桌布 咬紅燈籠的小羊', '', '天剛黑的田邊小路，綁紅緞帶的白小羊咬著發亮紅燈籠走著，遠處有亮燈紅磚老屋。', 'codex:wallpaper'),
                           ('plain-papercut', '羊年桌布 剪紙白羊配牡丹', '', '米白色剪紙山羊朝右上方躍起，四周有紅與粉紅牡丹花及金色雲，背後是深紅色。', 'codex:wallpaper'),
                           ('words-fu', '福壽安康', '', '深藍背景中，脖子綁紅蝴蝶結的胖小羊坐著微笑，左右兩側有紅色茶花。', 'codex:wallpaper')]},
               {'id': 'cute',
                'cls': 'wp-cute',
                'noun': '羊年手機桌布',
                'sizes': '(max-width: 720px) 46vw, 280px',
                'h2': '可愛羊年圖案桌布',
                'intro': '喜歡可愛畫風的人看這區，大多沒有字，放主畫面或鎖定畫面都合適；裡面有兩張寫著新年快樂和三羊開泰。',
                'images': [('plain-floral', '羊年桌布 台灣花布三隻小羊', '', '明亮奶油白背景上方大面積留空，底部紅粉牡丹花布小山坡上站著三隻白小羊。', 'codex:wallpaper'),
                           ('words-newyear', '新年快樂', '', '兩隻一大一小的小羊在深藍夜晚靠著坐在草地上，只露背影看著遠方的煙火。', 'codex:wallpaper'),
                           ('plain-cloud', '羊年桌布 趴雲上睡覺的小羊', '', '深藍天空中，捲毛白小羊趴在雲上閉眼睡覺，旁有兩朵小雲，雲底透出橘光。', 'codex:wallpaper'),
                           ('plain-stack', '羊年桌布 三隻圓小羊疊羅漢', '', '珊瑚粉紅底色，白、米、粉三隻圓滾滾笑臉小羊從下往上疊，最上面那隻頭頂一片綠葉', 'codex:wallpaper'),
                           ('plain-wool', '羊年桌布 捲捲羊毛裡的小羊', '', '磚紅背景下方鋪滿米白色捲羊毛，正中央只露出一張閉著眼睛的小羊臉。', 'codex:wallpaper'),
                           ('words-sanyang', '三羊開泰', '', '深藍綠底上有一輪大紅太陽，草坡上三隻長角白山羊靠著站立，閉眼微笑。', 'codex:wallpaper')]},
               {'id': 'design',
                'cls': 'wp-design',
                'noun': '羊年桌布',
                'sizes': '(max-width: 720px) 46vw, 280px',
                'h2': '有設計感的羊年圖騰桌布',
                'intro': '這 4 張比較有設計感，把白羊、金羊、剪影和圓形圖騰做得簡潔大方。適合平常喜歡素雅或藝術風格、不想太卡通的人。',
                'images': [('plain-gold', '羊年桌布 紅色圓台金羊雕像', '', '暗紅背景中，彎長角金色山羊雕像立在紅色圓台上，台邊有黃色小花與金珠。', 'codex:wallpaper'),
                           ('plain-moon', '羊年桌布 滿月前的山羊剪影', '', '山頂上有一隻長角山羊的黑色剪影，背後是大黃滿月與深藍夜空，底下是紫霧。', 'codex:wallpaper'),
                           ('plain-medallion', '羊年桌布 紅金色圓形羊圖騰', '', '黑藍背景正中有紅金色圓形圖騰，裡面是帶雲紋的回頭米白山羊，旁有梅花與雲。', 'codex:wallpaper'),
                           ('plain-plum', '羊年桌布 梅花紅日白山羊', '', '一隻長角白色山羊正面低頭，後方淡金紙底中央是紅太陽，旁邊有一枝大紅梅花。', 'codex:wallpaper')]},
               {'id': 'words',
                'cls': 'wp-words',
                'noun': '羊年手機桌布',
                'sizes': '(max-width: 720px) 46vw, 280px',
                'h2': '寫著祝福字的羊年桌布',
                'intro': '這四張寫上「平平安安」「羊年行大運」「吉羊如意」和「喜氣洋洋」。這種有字的圖很適合放鎖定畫面，一打開螢幕就看得到。',
                'images': [('words-pingan', '平平安安', '', '灰藍不織布背景上，羊媽媽和小羊靠在一起閉眼趴在綠草地，旁邊開著幾朵小花。', 'codex:wallpaper'),
                           ('words-dayun', '羊年行大運', '', '大紅色背景中，金色山羊朝右上方跳起，下方是紅色和橘色的雲朵與波浪。', 'codex:wallpaper'),
                           ('words-jiyang', '吉羊如意', '', '深綠背景中，一隻白色山羊坐在綠色雲朵上，旁邊伸出一枝白色玉蘭花。', 'codex:wallpaper'),
                           ('words-xiqi', '喜氣洋洋', '', '橘紅底色中，綁紅蝴蝶結的白小羊跳起大笑，旁有三個紅燈籠和金色紙片。', 'codex:wallpaper')]}],
  'copy': {'cta_title': '給親友做張有名字的祝福圖，加好友送 5\xa0張',
           'cta_text': '想傳新年問候給親友，也能另外在 LINE 做方形祝福圖，這不是桌布。點選單挑主題、寫上名字幾秒完成，加好友送 5 張，不用下載 App、不用綁卡。',
           'cta_more': '',
           'after_save': '直接存圖可能是縮小預覽，拿來當桌布會比較糊。加 LINE 好友再按一下送出，這張原尺寸的圖就送到你的 LINE，不用錢。',
           'save_hint': '    <p class="save-hint" data-ga-loc="save-hint"><b>喜歡哪張就點下面「加 LINE 好友，送你這張圖」，在 LINE 按送出即可收到原尺寸圖。</b><br>\n      一張一張領，想要幾張就多按幾次，不用錢。</p>\n'},
  'save_html': '  <section id="save">\n'
               '    <h2>拿到圖後如何設成手機桌布</h2>\n'
               '    <div class="wp-steps">\n'
               '      <div><h3>先把桌布存到手機</h3>\n'
               '        <ol class="flow">\n'
               '          <li>在這頁按圖下面「加 LINE 好友，送你這張圖」，到 LINE 後按「送出」。</li>\n'
               '          <li>在 LINE 聊天室點開收到的那張圖，把圖片存到手機裡。</li>\n'
               '          <li>找不到存圖的話，回聊天室點右上方選單，點「照片．影片」再按「選擇」，勾那張圖存到裝置。</li>\n'
               '          <li>存好後，iPhone 在「相簿」App，Android 在相簿裡的 LINE 資料夾。</li>\n'
               '        </ol></div>\n'
               '      <div><h3>iPhone 設定步驟</h3>\n'
               '        <ol class="flow">\n'
               '          <li>打開手機「設定」，往下找到並點「背景圖片」。</li>\n'
               '          <li>點「加入新的背景圖片」，選「照片」，挑剛剛存好的圖。</li>\n'
               '          <li>用兩根手指縮放、移動，把主角調到自己喜歡的位置。</li>\n'
               '          <li>按「加入」，再選「設為背景圖片組合」，鎖定畫面和主畫面就一起換好。</li>\n'
               '        </ol></div>\n'
               '      <div><h3>Android 換桌布</h3>\n'
               '        <p class="wp-brand">三星</p>\n'
               '        <ol class="flow">\n'
               '          <li>打開相簿點開那張圖，按右上角三個點的選單，選「設定為桌布」。</li>\n'
               '          <li>決定要放「鎖定螢幕」、「主螢幕」或兩個都放，按「完成」就好。</li>\n'
               '        </ol>\n'
               '        <p class="wp-brand">Pixel</p>\n'
               '        <ol class="flow">\n'
               '          <li>在主畫面空白處長按，接著點選「桌布和樣式」。</li>\n'
               '          <li>點「變更桌布」，再選要換「鎖定畫面」或「主畫面」。</li>\n'
               '          <li>按「選擇相片」挑出剛剛存好的那張桌布。</li>\n'
               '          <li>按下「預覽」看一下效果，沒問題就點「套用」。</li>\n'
               '        </ol></div>\n'
               '    </div>\n'
               '    <div class="wp-clock" id="clock">\n'
               '      <h3>時鐘看不清楚可以這樣改</h3>\n'
               '      <p>底色淺的圖，白色時鐘可能看不清楚。iPhone 按住鎖定畫面，點「自訂」、點時間就能改樣子。Pixel（Android 16 以上）按住主畫面空白處，點「桌布和樣式」，滑到「螢幕鎖定」再往上滑，點「時鐘」、選「顏色」，按「套用」。其他牌子 Android '
               '在鎖定螢幕設定找，名稱會不太一樣。</p>\n'
               '    </div>\n'
               '    <p class="wp-note">每支手機的型號和系統版本不同，畫面上按鈕的名稱和位置可能會稍微不一樣。</p>\n'
               '  </section>\n',
  'faq': [('羊年手機桌布免費領嗎？有張數限制嗎？', ['免費送，18 張羊年桌布都不用付錢，想領幾張就按幾次。', '每張圖下面點「加 LINE 好友，送你這張圖」再到 LINE 按送出，每次領一張原尺寸，也不會消耗新朋友送的 5 張免費做圖。']),
          ('小羊桌布放主畫面會被圖示擋住嗎？', ['挑沒有字、小羊在最下面而上方留空的圖，放主畫面就不會被 App 圖示蓋住小羊。', '至於寫著祝福語的款式，字放主畫面容易被遮到，改設成鎖定畫面看起來會清爽很多。']),
          ('這組羊年圖當手機桌布尺寸合適嗎？', ['這組都是 936×1664 像素、9:16 直式，現在許多手機螢幕更長，套用時左右兩側會裁掉一點，但中間的小羊與字都留得住。', '設桌布時也能用兩根手指縮放或移動，微調到順眼的位置就好。']),
          ('羊年桌布哪時換比較好？2027 除夕初一幾號？', ['想先換就先換，很多人過年前就換好了，也可以等到大年初一再換。', '2027 羊年的除夕是 2 月 5 日（星期五），大年初一在 2 月 6 日（星期六），看自己習慣的節奏換上就好。']),
          ('這些羊年桌布是拍照還是 AI 畫的？', ['全部都是早安圖王用 AI 做的，不是拍的照片，也不是真的手工作品。', '像金羊、絨毛質感、剪紙和花布風格，雖然看起來很立體逼真，其實都是 AI 畫出來的插畫效果。']),
          ('能把家人的名字印在羊年桌布上嗎？', ['這頁的桌布沒辦法改字，因為都是先完成好的圖檔。', '若想傳有名字的圖給親友，在早安圖王 LINE 點選單就能做方形祝福圖，不用綁卡、不用下載 App，新朋友送 5 張。'])],
  'related': ['chinese-new-year', 'new-year-wallpaper', 'cny-day1', 'new-year'],
  'more_only': ['cny-art', 'cny-eve', 'caishen', 'kaigong', 'yuanxiao', 'morning']}]
