# 遊戲腳本位於此檔案。

# 宣告該遊戲使用的角色。 color 參數
# 為角色的名稱著色。

default iname = "費哥"
default r_num = 0
default love1 = 0
default love2 = 0
default love3 = 0
default love4 = 0
default love5 = 0
default love6 = 0
default love7 = 0
default love8 = 0
default love9 = 0
default love10 = 0
default love11 = 0
default love12 = 0

define s1 = Character("Sophia", who_color="#FF69B4")

image Sophia1 = "01_Sophia_01.png"
image Sophia2 = "01_Sophia_02.png"
image Sophia3 = "01_Sophia_03.png"

define i2 = Character("Isabella", who_color="#FF69B4")

image Isabella1 = "02_Isabella_01.png"
image Isabella2 = "02_Isabella_02.png"
image Isabella3 = "02_Isabella_03.png"

define v3 = Character("Victoria", who_color="#FF69B4")

image Victoria1 = "03_Victoria_01.png"
image Victoria2 = "03_Victoria_02.png"
image Victoria3 = "03_Victoria_03.png"

define o4 = Character("Olivia", who_color="#FF69B4")

image Olivia1 = "04_Olivia_01.png"
image Olivia2 = "04_Olivia_02.png"
image Olivia3 = "04_Olivia_03.png"

define a5 = Character("Amelia", who_color="#FF69B4")

image Amelia1 = "05_Amelia_01.png"
image Amelia2 = "05_Amelia_02.png"
image Amelia3 = "05_Amelia_03.png"

define c6 = Character("Charlotte", who_color="#FF69B4")

image Charlotte1 = "06_Charlotte_01.png"
image Charlotte2 = "06_Charlotte_02.png"
image Charlotte3 = "06_Charlotte_03.png"

define g7 = Character("Gabriella", who_color="#FF69B4")

image Gabriella1 = "07_Gabriella_01.png"
image Gabriella2 = "07_Gabriella_02.png"
image Gabriella3 = "07_Gabriella_03.png"

define j8 = Character("Juliette", who_color="#FF69B4")

image Juliette1 = "08_Juliette_01.png"
image Juliette2 = "08_Juliette_02.png"
image Juliette3 = "08_Juliette_03.png"

define a9 = Character("Arabella", who_color="#FF69B4")

image Arabella1 = "09_Arabella_01.png"
image Arabella2 = "09_Arabella_02.png"
image Arabella3 = "09_Arabella_03.png"

define r10 = Character("Rosalie", who_color="#FF69B4")

image Rosalie1 = "10_Rosalie_01.png"
image Rosalie2 = "10_Rosalie_02.png"
image Rosalie3 = "10_Rosalie_03.png"

define a11 = Character("Anastasia", who_color="#FF69B4")

image Anastasia1 = "11_Anastasia_01.png"
image Anastasia2 = "11_Anastasia_02.png"
image Anastasia3 = "11_Anastasia_03.png"

define s12 = Character("Seraphina", who_color="#FF69B4")

image Seraphina1 = "12_Seraphina_01.png"
image Seraphina2 = "12_Seraphina_02.png"
image Seraphina3 = "12_Seraphina_03.png"

transform fullscreen:
    xysize (config.screen_width, config.screen_height)
    fit "cover"

transform fit_screen:
    xysize (config.screen_width, config.screen_height)
    fit "contain"

# MAP FIX V3: opaque imagemap with explicit pixel hotspots.
# Composite restores the original bright thumbnails on hover.
image school_map_hover = Composite(
    (640, 480),
    (0, 0), "images/地圖/學校_02.png",
    (211, 134), "images/地圖/學校_03.png",
    (288, 23), "images/地圖/學校_04.png",
    (273, 246), "images/地圖/學校_05.png",
    (499, 174), "images/地圖/學校_06.png",
    (38, 206), "images/地圖/學校_07.png",
    (438, 286), "images/地圖/學校_09.png",
    (141, 352), "images/地圖/學校_10.png",
    (450, 49), "images/地圖/學校_11.png",
    )

screen school_map():
    modal True
    zorder 100

    imagemap:
        ground Transform("images/地圖/學校_02.png", xysize=(config.screen_width, config.screen_height))
        idle Transform("images/地圖/學校_02.png", xysize=(config.screen_width, config.screen_height))
        hover Transform("school_map_hover", xysize=(config.screen_width, config.screen_height))
        alpha False
        cache False
        # 學校_03.png
        hotspot (int(211 * config.screen_width / 640), int(134 * config.screen_height / 480), int(122 * config.screen_width / 640), int(92 * config.screen_height / 480)) action Return("school_03")
        # 學校_04.png
        hotspot (int(288 * config.screen_width / 640), int(23 * config.screen_height / 480), int(122 * config.screen_width / 640), int(92 * config.screen_height / 480)) action Return("school_04")
        # 學校_05.png
        hotspot (int(273 * config.screen_width / 640), int(246 * config.screen_height / 480), int(122 * config.screen_width / 640), int(92 * config.screen_height / 480)) action Return("school_05")
        # 學校_06.png
        hotspot (int(499 * config.screen_width / 640), int(174 * config.screen_height / 480), int(122 * config.screen_width / 640), int(92 * config.screen_height / 480)) action Return("school_06")
        # 學校_07.png
        hotspot (int(38 * config.screen_width / 640), int(206 * config.screen_height / 480), int(122 * config.screen_width / 640), int(92 * config.screen_height / 480)) action Return("school_07")
        # 學校_09.png
        hotspot (int(438 * config.screen_width / 640), int(286 * config.screen_height / 480), int(122 * config.screen_width / 640), int(92 * config.screen_height / 480)) action Return("school_09")
        # 學校_10.png
        hotspot (int(141 * config.screen_width / 640), int(352 * config.screen_height / 480), int(122 * config.screen_width / 640), int(92 * config.screen_height / 480)) action Return("school_10")
        # 學校_11.png
        hotspot (int(450 * config.screen_width / 640), int(49 * config.screen_height / 480), int(122 * config.screen_width / 640), int(92 * config.screen_height / 480)) action Return("school_11")

# 遊戲從這裡開始。
label start:

label room_scene:

    hide screen school_map
    scene expression "images/房間男3_2.png" at fullscreen
    stop sound
    play music "audio/BGM/room.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/室內/時鐘1.ogg"

    show Sophia3 at fullscreen

    "夢裡，一名陌生的女孩俯身看著我。"
    s1 "起床囉。"
    
    hide Sophia3

    "睜開眼，房裡只有我一個人。那個聲音卻還留在耳邊。"
    "...我...我叫..."
    
    $ iname = renpy.input("請輸入你的名字?") or "費哥"
    
    iname "起來囉，迎接殘酷而又美好的一天。"
    
    stop music fadeout 2.0
    
    play sound "audio/SE/室內/門5.ogg"
    
    pause 1.0

label end_turn:
    scene expression "images/地圖/學校_02.png" at fullscreen
    stop sound
    play music "audio/BGM/春.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/其他/喀.ogg"
    
    window hide
    call screen school_map
    jump expression _return

label go_home:

    hide screen school_map
    scene expression "images/房間男3_2.png" at fullscreen
    stop sound
    play music "audio/BGM/room.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/室內/門5.ogg"


    menu:
        "去Sophia那兒看看":
            call girl_room
            jump go_home

        "睡覺":
            "Sleep...Zzz...Zzz..."
            
            play sound "audio/SE/室內/時鐘1.ogg"
            
            pause 3.0
            
            iname "起床囉，今天又是一個新的開始。"
            
            stop music fadeout 2.0
            
            play sound "audio/SE/室內/門5.ogg"
            
            pause 1.0
            
            jump end_turn
    
    return

label girl_room:
    scene expression "images/girl_room.png" at fullscreen
    stop sound
    play music "audio/BGM/柔和系2.ogg" fadeout 1.0 fadein 1.0

    if 0 == love1:
        "搬來之後，我一直沒機會向隔壁房的 Sophia 打招呼。今天終於鼓起勇氣敲了門。"
        iname "不好意思，我是住隔壁的 [iname]。現在方便嗎？"
        s1 "請進，門沒鎖！"
        play sound "audio/SE/室內/門5.ogg"
        show Sophia1 at fit_screen

        s1 "你好，我是 Sophia。桌上有點亂，別介意。"
        play sound "audio/SE/心情/思考.ogg"
        iname "妳的聲音……好像在哪裡聽過。"
        s1 "我們今天才第一次見面吧？"
        iname "嗯，大概是我睡迷糊了。需要幫忙整理嗎？"
        s1 "那幫我把這幾本書放到架子上，好嗎？"
        "我們一邊整理，一邊聊起搬來這裡的生活。原本的拘謹漸漸消失了。"
        s1 "謝謝你。下次過來，我泡茶請你喝。"
        iname "好，那就說定了。"

        $ love1 = 1

    elif 1 == love1:
        "敲門後，房裡很快傳來回應。"
        s1 "[iname]？進來吧！"
        play sound "audio/SE/室內/門5.ogg"
        show Sophia2 at fit_screen

        s1 "上次答應你的茶，我可沒忘記。"
        iname "我也帶了餅乾，剛好配茶。"
        s1 "你怎麼知道我喜歡這種？"
        iname "不知道，只是挑了我覺得最好吃的。"
        play sound "audio/SE/音效/輕快的聲音2.ogg"
        s1 "那看來我們滿合得來的。"
        "她把另一只杯子推到我面前，替我留出桌邊的位置。"
        iname "以後有空，還能來找妳聊天嗎？"
        s1 "可以呀。記得敲門，還有……餅乾也歡迎。"

        $ love1 = 2

    elif 2 <= love1:
        "我敲了敲門，得到 Sophia 的回應後才走進房間。"
        play sound "audio/SE/室內/門5.ogg"
        $ r_num = renpy.random.randint(1, 3)

        if 1 == r_num:
            show Sophia1 at fit_screen

            s1 "[iname]，幫我選一本今晚要看的書吧。"
            iname "這本旅行散文怎麼樣？"
            s1 "好啊。看到想去的地方，我就夾上書籤。"
            iname "那下次一起研究路線。"
            s1 "說好了，你可不能只負責選書喔。"

        elif 2 == r_num:
            show Sophia2 at fit_screen

            s1 "今天的茶泡得比上次淡一點，你嚐嚐。"
            iname "剛剛好。妳記得我上次說的話？"
            s1 "當然，總不能讓客人每次都偷偷加水吧。"
            iname "原來被妳發現了。"
            s1 "下次直接告訴我就好，我想知道你喜歡什麼。"

        elif 3 == r_num:
            show Sophia3 at fit_screen

            s1 "你來得正好，我整理出幾張以前旅行的照片。"
            iname "這張夕陽很漂亮，是在哪裡拍的？"
            s1 "海邊。那天等了好久，才等到雲散開。"
            iname "難怪妳看起來這麼開心。"
            s1 "下次一起去吧。這樣照片裡就不會只有我了。"

    hide Sophia1
    hide Sophia2
    hide Sophia3
    "向 Sophia 道別後，我回到自己的房間。"
    return

label classroom:
    scene expression "images/教室_0.png" at fullscreen
    stop sound
    play music "audio/BGM/學校2.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/學校/上課鐘聲3.ogg"

    if 0 == love11:
        "教室裡，一位老師正在整理講義。"
        show Anastasia2 at fit_screen

        a11 "你好，我是 Anastasia 老師。來找座位嗎？"
        iname "老師好，我叫 [iname]。想先熟悉一下教室。"
        a11 "歡迎。這份課程簡介給你，有問題隨時問我。"
        iname "謝謝老師，我會仔細看的。"
        a11 "慢慢來，先找到自己感興趣的部分。"

        $ love11 = 1

    elif 1 == love11:
        show Anastasia1 at fit_screen

        a11 "[iname]，上次的課程簡介看過了嗎？"
        iname "看過了，不過有一道例題不太懂。"
        a11 "我們一起看。先把已知條件圈起來。"
        play sound "audio/SE/其他/叮.ogg"
        iname "啊，原來要從這裡開始！"
        a11 "沒錯。願意開口問，就是進步的第一步。"

        $ love11 = 2

    elif 2 == love11:
        $ r_num = renpy.random.randint(1, 3)

        if 1 == r_num:
            show Anastasia1 at fit_screen

            a11 "今天的練習，你想先試試哪一題？"
            iname "最後那題，感覺很有挑戰。"
            a11 "很好，先試著寫，我在這裡。"

        elif 2 == r_num:
            show Anastasia2 at fit_screen

            iname "老師，我終於自己解出來了！"
            a11 "做得好。能說說你的解法嗎？"
            iname "可以，這次換我來講。"
            a11 "好，我洗耳恭聽。"

        elif 3 == r_num:
            show Anastasia3 at fit_screen

            a11 "讀累了嗎？先看看窗外，讓眼睛休息一下。"
            iname "老師也休息一下吧。"
            a11 "好，等休息完，我們再一起加油。"

    return

label girl_toilet:
    scene expression "images/女廁所內_2.png" at fullscreen
    stop sound
    play music "audio/BGM/安祥.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/室內/門5.ogg"

    if 0 == love8:
        "我在門口聽見有人求助，便探頭確認。"
        show Juliette2 at fit_screen

        play sound "audio/SE/自然/水滴落下1.ogg"
        j8 "不好意思，可以幫我叫一下工友嗎？水龍頭關不緊。"
        iname "好，我這就去。"
        j8 "謝謝！我叫 Juliette。"
        iname "我叫 [iname]。妳先離積水遠一點吧。"
        j8 "嗯，你也小心別滑倒。"

        $ love8 = 1

    elif 1 == love8:
        show Juliette1 at fit_screen

        j8 "[iname]，你來得正好！上次還沒好好謝謝你。"
        iname "水龍頭修好了嗎？"
        j8 "修好了。多虧你幫忙找人。"
        iname "小事而已，我在外面等妳吧。"
        j8 "好，等一下請你喝果汁！"

        $ love8 = 2

    elif 2 == love8:
        $ r_num = renpy.random.randint(1, 3)

        if 1 == r_num:
            show Juliette1 at fit_screen

            j8 "[iname]，今天也一起去買果汁嗎？"
            iname "好啊，這次換我請。"
            j8 "那我可要慢慢挑了。"

        elif 2 == r_num:
            show Juliette2 at fit_screen

            j8 "放心，今天水龍頭很乖。"
            iname "那我這個臨時跑腿的可以休息了？"
            j8 "可以呀，陪我聊聊天就好。"

        elif 3 == r_num:
            show Juliette3 at fit_screen

            j8 "我正準備走，你也要回去了嗎？"
            iname "嗯，要一起走到校門口嗎？"
            j8 "好呀，等我一下，馬上就來。"

    return

label police_office:
    scene expression "images/police.png" at fullscreen
    stop sound
    play music "audio/BGM/冷靜系.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/室內/門5.ogg"

    if 0 == love12:
        "我把在公車站撿到的錢包帶進警察局，一名女警從櫃檯後抬起頭。"
        show Seraphina1 at fit_screen

        s12 "你好，有什麼需要幫忙的嗎？"
        iname "我撿到這個錢包，想交給你們。"
        s12 "謝謝你送過來。我是 Seraphina，請問怎麼稱呼你？"
        iname "我叫 [iname]，是在附近的站牌旁撿到的。"
        s12 "[iname]……好的，我記下來了。能再告訴我大概的時間嗎？"
        "我回想剛才的經過，她耐心地逐項確認。"
        iname "希望失主能早點找回去。"
        s12 "我們會處理的。對方發現東西沒少，一定會鬆一口氣。"
        s12 "回去路上小心，也謝謝你的熱心。"

        $ love12 = 1

    elif 1 == love12:
        show Seraphina2 at fit_screen

        s12 "[iname]，又見面了。是來問錢包的事嗎？"
        iname "嗯，剛好經過，想知道有沒有找到失主。"
        s12 "已經領回去了。對方還特別拜託我們向你道謝。"
        iname "太好了，我一直怕裡面有什麼急用的東西。"
        s12 "你看起來比失主還緊張呢。"
        iname "換成我弄丟錢包，大概連午餐都沒著落了。"
        play sound "audio/SE/音效/輕快的聲音2.ogg"
        "她原本認真的神情放鬆下來，輕輕笑了一聲。"
        s12 "那你可要收好自己的。下次見面，希望也只是這樣輕鬆聊聊。"
        iname "好，妳也別忙到忘記吃午餐。"

        $ love12 = 2

    elif 2 <= love12:
        $ r_num = renpy.random.randint(1, 3)

        if 1 == r_num:
            show Seraphina1 at fit_screen

            s12 "[iname]，你站在公告欄前看了好久。"
            iname "這張防詐宣導畫得很有趣，是妳做的嗎？"
            s12 "嗯，希望大家願意多看兩眼。會太花俏嗎？"
            iname "不會，連我都把提醒看完了。"
            s12 "那就值得了。你的感想，我收下了。"

        elif 2 == r_num:
            show Seraphina2 at fit_screen

            s12 "今天怎麼這麼安靜？有心事？"
            iname "只是看到妳在忙，不想打斷妳。"
            s12 "剛好告一段落。我有幾分鐘，可以聽你說。"
            iname "那就聊聊今天遇到的趣事吧。"
            s12 "好啊，值班時能聽到一件開心的事也不錯。"

        elif 3 == r_num:
            show Seraphina3 at fit_screen

            s12 "來得真巧，我正準備下班。"
            iname "辛苦了。今天有好好吃飯嗎？"
            s12 "有，你上次的提醒我還記得。倒是晚餐還沒決定。"
            iname "附近有間麵店，要不要一起去？"
            s12 "好，等我交接完。今天換你介紹熟悉的地方給我。"

    hide Seraphina1
    hide Seraphina2
    hide Seraphina3
    return

label beach_scene:
    scene expression "images/海.png" at fullscreen
    stop sound
    play music "audio/BGM/夏.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/人/步行.ogg"

    iname "今天的海……比想像中還漂亮。"

    iname "風吹起來涼涼的，海浪的聲音也讓人很放鬆。"

    iname "難得都來到海邊了，只站在這裡看，好像有點可惜。"

    iname "嗯……下去游一下好了。"

    iname "反正看起來浪也不算大。"

    # 如果有游泳或海面的背景，可以在這裡切換
    # scene beach_sea
    # with dissolve

    iname "呼……海水比我想像中的還冷。"

    iname "不過游一游之後，感覺還不錯。"

    iname "再往前一點好了……"

    pause 1.0

    iname "……咦？"

    play music "audio/BGM/恐怖.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/人/心跳鼓動.ogg" loop
    iname "奇怪，我是不是游得太遠了？"

    iname "岸邊看起來……怎麼突然變得這麼遠？"

    iname "算了，先游回去。"

    pause 1.0

    iname "呼……呼……"

    iname "怎麼回事？"

    iname "我明明一直往岸邊游……為什麼距離好像完全沒有變？"

    iname "不行……手開始沒力了。"

    iname "冷靜一點……不能慌。"

    iname "慢慢游……慢慢游就好……"

    pause 1.5

    iname "哈……哈……"

    iname "糟了……"

    iname "腳……抽筋了……"

    iname "等等……"

    iname "有人嗎……？"

    iname "救……"

    pause 1.0

    iname "不行……喊不出聲……"

    iname "好累……"

    iname "眼睛……也快睜不開了……"

    iname "早知道……就不該游這麼遠……"

    iname "……"

    iname "海浪的聲音……"

    iname "怎麼突然……變得這麼遠……"

    stop sound fadeout 2.0
    stop music fadeout 2.0

    pause 2.0

    jump bad_end

label bad_end:
    scene black
    stop sound fadeout 1.0
    play music "audio/BGM/恐怖.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/感情音效/短音03.ogg"

    centered "{size=60}THE END{/size}"

    pause 2.0

    centered "{size=38}沉入海中的夏日{/size}"

    pause 3.0

    return

label end_run_menu:
    stop sound fadeout 0.5
    
    menu:
        "回家":
            jump go_home
        "再到處逛逛":
            jump end_turn

label school_03:
    scene expression "images/校舍2_0.png" at fullscreen
    stop sound
    play music "audio/BGM/女主角.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/人/步行.ogg"
    
    if 0 == love3:
        "午後的陽光從校舍旁的樹葉間灑落，微風吹過，帶著淡淡的青草香。"

        "我沿著校舍旁的小路走著，正準備回教室，忽然看見前方站著一名女孩。"
        
        show Victoria2 at fit_screen
        
        iname "……"

        iname "好漂亮……"
    
        "我不小心把心裡的話說了出來。"
    
        v3 "嗯？"
    
        "女孩抬起頭，正好與我四目相接。"
    
        iname "啊！沒、沒什麼！"
    
        v3 "真的嗎？"
    
        "她微微歪著頭，嘴角帶著一點笑意。"
    
        v3 "可是我好像聽到有人說『好漂亮』。"
    
        iname "妳聽錯了。"
    
        v3 "這附近好像只有我們兩個耶。"
    
        iname "……"
    
        v3 "呵呵。"
    
        "她忍不住笑了起來。"
    
        v3 "你這個人還滿有趣的。"
    
        iname "第一次見面就這樣取笑別人，也沒好到哪裡去吧。"
    
        v3 "我們是第一次見面嗎？"
    
        iname "咦？"
    
        v3 "你真的完全不記得我？"
        
        hide Victoria2
    
        "女孩向前走了兩步，抬頭仔細看著我。"
        
        show Victoria2 at fullscreen
    
        play sound "audio/SE/人/心跳鼓動.ogg"
        "距離突然拉近，讓我下意識往後退了一小步。"

        $ love3 = 1
    
    elif 1 == love3:
    
        show Victoria1 at fit_screen
    
        iname "等等……我們以前見過？"

        v3 "也不能算正式見過啦。"
    
        v3 "之前放學的時候，你不是幫忙把散落在走廊上的講義撿起來嗎？"
    
        iname "之前……"
    
        play sound "audio/SE/心情/思考.ogg"
        "我想了一下，隱約記得之前確實有這麼一回事。"
    
        iname "原來那時候妳也在？"
    
        v3 "嗯。"
    
        v3 "我本來想跟你說謝謝，結果你撿完之後就直接走掉了。"
    
        iname "那只是順手而已，不用特別道謝啦。"
    
        v3 "可是對我來說，還是幫了很大的忙。"
    
        "女孩露出溫柔的笑容。"
    
        v3 "所以……謝謝你。"
    
        iname "嗯……不客氣。"
    
        "奇怪。"
    
        "明明只是很普通的一句道謝，我卻突然不知道該把視線放在哪裡。"
    
        v3 "你臉紅了？"
    
        iname "才沒有。"
    
        v3 "有喔。"
    
        iname "是太陽曬的。"
    
        v3 "這裡明明是陰影下面。"
    
        iname "……"
    
        v3 "噗……哈哈哈。"
    
        iname "妳很喜歡捉弄人是不是？"
    
        v3 "可能只喜歡捉弄反應有趣的人。"
    
        iname "所以我變成妳的玩具了？"
    
        v3 "目前還在觀察。"
    
        iname "拜託不要觀察這種奇怪的事情。"
    
        $ love3 = 2
    
    elif 2 == love3:
        $ r_num = renpy.random.randint(1, 3)
        
        if 1 == r_num:
            show Victoria1 at fullscreen
        elif 2 == r_num:
            show Victoria2 at fullscreen
        elif 3 == r_num:
            show Victoria3 at fit_screen
            
        v3 "你現在要去哪裡？"

        iname "準備到處走走。妳呢？"

        v3 "我也是。"

        v3 "可是……"

        iname "可是？"

        v3 "我剛轉來沒多久，還不是很熟這棟校舍。"

        iname "迷路了？"

        v3 "才、才不是迷路。"

        iname "那妳站在這裡做什麼？"

        v3 "……確認方向。"

        iname "那就是迷路吧。"

        v3 "不一樣。"

        iname "哪裡不一樣？"

        v3 "女生說不一樣，就是不一樣。"

        iname "這是什麼奇怪的規則……"
    
        v3 "所以，你願不願意帶我走走？" 
        
        iname "當然可以。" 
        
        v3 "真的？" 
        
        iname "反正我也正好要走走。" 
        
        v3 "那就麻煩你囉。" 
        
        "女孩走到我的身旁。"
        "淡淡的髮香隨著微風飄來。"
        
        v3 "走吧。" 
        
        iname "嗯。" 
        
        "我們並肩沿著校舍旁的小路向前走去。"
    
    jump end_run_menu
    
label school_04:
    scene expression "images/中型終點站_0.png" at fullscreen
    stop sound
    play music "audio/BGM/冷靜系.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/人/步行.ogg"

    menu:
        "去警察局":
            call police_office

        "去海邊走走":
            jump beach_scene

        "在這等公車":
            if 0 == love5:
                "站牌旁，一名戴著眼鏡的女孩正低頭看書。"
                show Amelia2 at fit_screen

                iname "不好意思，往圖書館的公車是在這裡等嗎？"
                a5 "對，下一班還要五分鐘。你也喜歡看書？"
                iname "偶爾。妳手上那本好看嗎？"
                a5 "很好看……差點讓我錯過公車。我叫 Amelia。"
                iname "我叫 [iname]。車來了，我提醒妳。"
                a5 "謝謝，那我就放心看完這一頁了。"

                $ love5 = 1

            elif 1 == love5:
                show Amelia1 at fit_screen

                a5 "[iname]，又見面了。今天也去圖書館？"
                iname "嗯，想找妳上次看的那本書。"
                play sound "audio/SE/其他/叮.ogg"
                a5 "我看完了，可以借你。"
                iname "真的？我會好好保管的。"
                a5 "看完再告訴我，你最喜歡哪一段。"
                iname "好，下次就在這裡聊。"

                $ love5 = 2

            elif 2 == love5:
                $ r_num = renpy.random.randint(1, 3)

                if 1 == r_num:
                    show Amelia1 at fit_screen

                    iname "今天的粉紅眼鏡很適合妳。"
                    a5 "你連這個都注意到了？"
                    iname "因為剛剛一直在找妳啊。"
                    a5 "那……下次我也會留意你有沒有來。"

                elif 2 == r_num:
                    show Amelia2 at fit_screen

                    a5 "今天想看推理故事，還是旅行散文？"
                    iname "妳推薦哪本，我就看哪本。"
                    a5 "這麼相信我？那我得認真選了。"
                    iname "慢慢選，反正公車還沒來。"

                elif 3 == r_num:
                    show Amelia3 at fit_screen

                    iname "今天打扮得很清爽，要出門走走？"
                    a5 "想去書店逛逛。你有空嗎？"
                    iname "有啊，一起去吧。"
                    a5 "太好了，這次不用一個人挑書了。"

    jump end_run_menu
    
label school_05:
    scene expression "images/走廊_0.png" at fullscreen
    stop sound
    play music "audio/BGM/學校2.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/人/步行.ogg"
    menu:
        "前往教室":
            call classroom
        
        "在這走走":
            if 0 == love9:
                "走廊的布告欄前，一名女孩正在貼海報。"
                show Arabella2 at fit_screen

                iname "需要幫忙扶住嗎？"
                a9 "太好了！幫我按住左邊就行。"
                iname "這樣有貼正嗎？"
                a9 "剛剛好！我是 Arabella，謝謝你。"
                iname "我叫 [iname]。海報畫得很好看。"
                a9 "嘿嘿，那是我畫的喔。"

                $ love9 = 1

            elif 1 == love9:
                show Arabella1 at fit_screen

                a9 "[iname]！上次的海報，已經有人來報名了。"
                iname "看來妳的畫很受歡迎。"
                play sound "audio/SE/音效/輕快的聲音2.ogg"
                a9 "也有你的功勞。這張小書籤送你。"
                iname "也是妳畫的？我會好好收藏。"
                a9 "你喜歡就好，下次再畫別的給你看。"

                $ love9 = 2

            elif 2 == love9:
                $ r_num = renpy.random.randint(1, 3)

                if 1 == r_num:
                    show Arabella1 at fit_screen

                    a9 "新海報用藍色還是綠色比較好？"
                    iname "藍色吧，像今天的天空。"
                    a9 "好，就聽你的！"

                elif 2 == r_num:
                    show Arabella2 at fit_screen

                    a9 "我的貼海報搭檔來啦。"
                    iname "今天也有任務？"
                    a9 "今天休息，陪我散個步就好。"

                elif 3 == r_num:
                    show Arabella3 at fit_screen

                    a9 "我想畫走廊的風景，你願意當模特兒嗎？"
                    iname "可以，不過別把我畫得太呆。"
                    a9 "放心，我會畫出你最好看的樣子。"
            
    jump end_run_menu
    
label school_06:
    scene expression "images/校舍裡_0.png" at fullscreen
    stop sound
    play music "audio/BGM/柔和系2.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/室內/門5.ogg"
    menu:
        "前往女廁":
            call girl_toilet
            
        "待在這兒":
            if 0 == love10:
                "窗邊，一名女孩正在整理散落的筆記。"
                show Rosalie2 at fit_screen

                iname "這張也是妳的嗎？"
                play sound "audio/SE/心情/唉呀呀.ogg"
                r10 "對！謝謝你，剛剛被風吹散了。"
                iname "我幫妳壓住這邊吧。"
                r10 "太好了。我叫 Rosalie，你呢？"
                iname "我叫 [iname]。很高興認識妳。"

                $ love10 = 1

            elif 1 == love10:
                show Rosalie1 at fit_screen

                r10 "[iname]，今天我有帶資料夾喔。"
                iname "這下不怕風吹了。"
                r10 "不過，還是希望你能留下來陪我一下。"
                iname "好啊，剛好我也想休息。"
                r10 "那就一起坐這裡吧。"

                $ love10 = 2

            elif 2 == love10:
                $ r_num = renpy.random.randint(1, 3)

                if 1 == r_num:
                    show Rosalie1 at fit_screen

                    r10 "今天也幫你留了位子。"
                    iname "妳怎麼知道我會來？"
                    r10 "不知道呀，只是有點期待。"

                elif 2 == r_num:
                    show Rosalie2 at fit_screen

                    r10 "筆記終於整理完了！"
                    iname "辛苦了，要去買點喝的嗎？"
                    r10 "好，跟你一起去。"

                elif 3 == r_num:
                    show Rosalie3 at fit_screen

                    iname "今天心情不錯？"
                    r10 "嗯，事情都忙完了，又剛好遇見你。"
                    iname "那就再聊一會兒吧。"
                    r10 "好呀，我不趕時間。"
            
    jump end_run_menu
    
label school_07:
    scene expression "images/操場夏_0.png" at fullscreen
    stop sound
    play music "audio/BGM/夏.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/人/步行.ogg"

    if 0 == love2:

        iname "今天天氣真好……偶爾來操場走走，好像也不錯。"

        show Isabella2 at fit_screen
    
        i2 "嘿——！小心！"
    
        iname "咦？"
    
        i2 "球！球滾到你那邊去了！"
    
        iname "喔……這個嗎？"
    
        i2 "對對對！麻煩幫我踢回來一下！"
    
        iname "接好囉。"
    
        i2 "來吧！"
    
        iname "嘿！"
    
        play sound "audio/SE/其他/咚.ogg"
        i2 "哇！漂亮！正中紅心！"
    
        iname "只是把球踢回去而已，沒那麼誇張吧。"
    
        i2 "哈哈，稱讚別人的時候就是要誇張一點嘛！"
        
        $ love2 = 1
    
    elif 1 == love2:
    
        show Isabella1 at fit_screen
    
        iname "妳還真有精神。"
    
        i2 "今天天氣這麼好，沒精神不是太浪費了嗎？"
    
        iname "這倒也是。"
    
        i2 "你是第一次來這邊嗎？以前好像沒看過你。"
    
        iname "沒有，我偶爾會來，只是平常不太會在操場待太久。"
    
        i2 "原來如此。難怪我沒印象。"
    
        iname "妳每天都來？"
    
        i2 "差不多吧！跑跑步、曬曬太陽，有時候跟朋友玩球。"
    
        iname "難怪看起來這麼有活力。"
    
        i2 "咦？這算是在稱讚我嗎？"
    
        iname "應該算吧。"
    
        i2 "什麼叫『應該算』啦！"
    
        iname "好吧，是稱讚。"
    
        i2 "嘿嘿，那我就收下了。"
    
        iname "妳很容易滿足嘛。"
    
        i2 "開心一點又不用花錢，當然要多開心一點啊。"
    
        iname "……這句話好像滿有道理的。"
    
        i2 "對吧？"
    
        i2 "而且你剛剛一個人站在這裡，看起來一副心事重重的樣子。"
    
        iname "有這麼明顯嗎？"
    
        i2 "非常明顯。"
    
        iname "我只是在想一些事情而已。"
    
        i2 "那就先別想啦。"
        
        $ love2 = 2
    
    elif 2 == love2:
        
        $ r_num = renpy.random.randint(1, 3)
        
        if 1 == r_num:
            show Isabella1 at fullscreen
        elif 2 == r_num:
            show Isabella2 at fullscreen
        elif 3 == r_num:
            show Isabella3 at fit_screen
        
        iname "咦？"
    
        i2 "有些事情坐在房間裡想一百次也不會有答案。"
    
        i2 "不如先跑一圈，等腦袋清醒一點再想。"
    
        iname "妳該不會是在邀我跑步吧？"
    
        i2 "答對了！"
    
        iname "可是我今天完全沒打算運動。"
    
        i2 "人生就是要有一點突發事件才有趣嘛。"
    
        iname "這種突發事件聽起來會很累。"
    
        i2 "放心，我會跑慢一點。"
    
        iname "……"
    
        i2 "怎麼？怕輸給女生？"
    
        iname "妳這激將法也太明顯了。"
    
        i2 "那你中不中計？"
    
        iname "……一圈而已。"
    
        i2 "成交！"
    
        i2 "從這裡開始，跑到前面的球門，再繞回來！"
    
        iname "等等，妳不是說慢慢跑嗎？"
    
        i2 "預備——"
    
        iname "喂，我還沒準備好！"
    
        play sound "audio/SE/人/步行.ogg"
        i2 "三、二、一——跑！"
    
        iname "喂！"
    
        i2 "哈哈哈！快點快點！"
    
        iname "這傢伙……"
    
        iname "不過……"
    
        iname "好像真的讓人沒辦法一直悶悶不樂。"
    
        i2 "你在後面碎碎念什麼啊？再不快點我就要贏囉！"
    
        iname "誰說我要輸了！"
    
        i2 "那就來追我啊！"

    jump end_run_menu

label school_09:
    scene expression "images/中庭秋_1.png" at fullscreen
    stop sound
    play music "audio/BGM/秋.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/人/步行.ogg"

    if 0 == love7:
        "中庭的長椅旁，一名女孩正伸手接住飄落的葉子。"
        show Gabriella3 at fit_screen

        iname "在收集落葉嗎？"
        g7 "嗯，想挑幾片漂亮的，拿來做書籤。"
        iname "這片如何？顏色很完整。"
        g7 "正好！謝謝你，我叫 Gabriella。"
        iname "我叫 [iname]。原來落葉還能這樣用。"
        g7 "下次做好了，拿給你看。"

        $ love7 = 1

    elif 1 == love7:
        show Gabriella2 at fit_screen

        play sound "audio/SE/音效/輕快的聲音2.ogg"
        g7 "[iname]，書籤做好了，這張送你。"
        iname "是我撿的那片！妳今天穿的是社團服裝？"
        g7 "嗯，剛練習完茶會接待，就來這裡等你。"
        iname "謝謝，我會好好珍惜的。"
        g7 "你喜歡就好，我還擔心太簡單了。"
        iname "親手做的，才特別啊。"

        $ love7 = 2

    elif 2 == love7:
        $ r_num = renpy.random.randint(1, 3)

        if 1 == r_num:
            show Gabriella1 at fit_screen

            iname "今天換成綠色的茶會服裝了？"
            g7 "嗯，順便帶了自己烤的餅乾，要嚐一塊嗎？"
            iname "好香！妳也坐下來一起吃吧。"
            g7 "好，這次終於可以慢慢喝茶了。"

        elif 2 == r_num:
            show Gabriella2 at fit_screen

            g7 "歡迎光臨，今天想喝點什麼？"
            iname "一杯紅茶，再加一個聊天的朋友。"
            g7 "後面那項，菜單上可沒有喔。"
            iname "那等妳練習完，我再邀請妳。"
            g7 "不用等了，我現在就有空。"

        elif 3 == r_num:
            show Gabriella3 at fit_screen

            g7 "今天不找落葉，陪我繞中庭走走吧。"
            iname "好啊，難得看妳空著手。"
            g7 "偶爾也想只看風景，不急著做什麼。"
            iname "那我們慢慢走。"

    jump end_run_menu

label school_10:
    scene expression "images/游泳池_0.png" at fullscreen
    stop sound
    play music "audio/BGM/春.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/自然/水滴落下1.ogg"

    if 0 == love4:
        "泳池的水面映著陽光，一名女孩正在池邊休息。"
        show Olivia3 at fit_screen

        o4 "來游泳的嗎？"
        iname "只是來看看。妳剛練習完？"
        o4 "嗯！我是 Olivia，常常來這裡。"
        iname "我叫 [iname]。下次來，可以找妳嗎？"
        o4 "當然。有人陪我聊天，休息也比較有趣。"
        iname "那就說定了。"

        $ love4 = 1

    elif 1 == love4:
        show Olivia2 at fit_screen

        o4 "[iname]，你真的來了！"
        iname "說好要來找妳嘛。今天不游泳？"
        o4 "今天休息，來池邊吹吹風。"
        iname "那我陪妳坐一會兒？"
        o4 "好啊。這個位置，我剛好幫你留著。"
        "她往旁邊挪了挪，笑著拍了拍身旁的長椅。"

        $ love4 = 2

    elif 2 == love4:
        $ r_num = renpy.random.randint(1, 3)

        if 1 == r_num:
            show Olivia1 at fit_screen

            iname "今天是天使來泳池散步？"
            o4 "是活動的服裝啦！剛拍完照，順路來找你。"
            iname "很適合妳。要在這裡再拍一張嗎？"
            play sound "audio/SE/其他/喀.ogg"
            o4 "好啊，把水面的光也拍進去喔。"

        elif 2 == r_num:
            show Olivia2 at fit_screen

            o4 "今天也來陪我吹風？"
            iname "嗯，老位置還空著嗎？"
            o4 "一直替你留著呢。"
            iname "那我可要常來了。"

        elif 3 == r_num:
            show Olivia3 at fit_screen

            o4 "來得正好，幫我計時好不好？"
            iname "沒問題，準備挑戰自己的紀錄？"
            o4 "嗯！有你加油，感覺能再快一點。"
            iname "交給我吧。準備好了就開始！"

    jump end_run_menu

label school_11:
    scene expression "images/校門外冬_0.png" at fullscreen
    stop sound
    play music "audio/BGM/冬.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/人/步行.ogg"

    if 0 == love6:
        "走出校門時，一張傳單被風吹到了我的腳邊。"
        show Charlotte3 at fit_screen

        c6 "啊，那是我的！"
        iname "接好了。是社團活動的傳單？"
        c6 "嗯，謝謝你！我是 Charlotte，正在幫忙宣傳。"
        iname "我叫 [iname]。活動有什麼好玩的？"
        c6 "有表演，還有茶點。來的話，我帶你逛！"
        iname "聽起來不錯，我記下了。"

        $ love6 = 1

    elif 1 == love6:
        show Charlotte1 at fit_screen

        iname "Charlotte，今天換上旗袍了？"
        c6 "剛試完活動服裝。藍色這套怎麼樣？"
        iname "很適合妳，看起來很有精神。"
        c6 "那我就放心了，剛才還有點緊張呢。"
        iname "下次需要幫忙，叫我一聲就好。"
        c6 "說定了！有你在，我會安心一點。"

        $ love6 = 2

    elif 2 == love6:
        $ r_num = renpy.random.randint(1, 3)

        if 1 == r_num:
            show Charlotte1 at fit_screen

            c6 "可以幫我拍張照嗎？想把校門也拍進去。"
            iname "沒問題，站這邊光線比較好。"
            c6 "記得把藍色髮帶也拍清楚喔。"
            play sound "audio/SE/其他/喀.ogg"
            iname "交給我，笑一個！"

        elif 2 == r_num:
            show Charlotte2 at fit_screen

            iname "今天是紅色旗袍，真亮眼。"
            c6 "這樣你一出校門，就能找到我了。"
            iname "原來是在等我？"
            c6 "嗯，想邀你一起去喝杯熱茶。"

        elif 3 == r_num:
            show Charlotte3 at fit_screen

            c6 "[iname]，今天忙完了，一起走一段嗎？"
            iname "好啊，今天不用發傳單了？"
            c6 "不用，今天只想輕鬆聊聊天。"
            iname "那就慢慢走，我聽妳說。"

    jump end_run_menu


    return
