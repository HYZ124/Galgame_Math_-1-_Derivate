# ============================================================
# 单独约会（第二轮增补）：date9 云曦 · 食堂照片重建计划 / date10 社长 · 白天的旧书店
# 这两段的主题是「她们各自的属性表」：云曦把自己的表挂在屏幕左边逐行讲，
# 社长那份是云曦整理的观察日志，挂在右边，本人一边否认一边对上号。
# 表的定义、数值和 tr_add() / screen her_card 都在 game/traits.rpy。
#
# 写法和 dates.rpy / dates_more.rpy 相同：路线门槛 → 亮表 → 情绪高点的 menu
# （A 直接回应 +3 / B 替对方着想 +1）→ 半身像三件套 → 纪念品（$ keep("d9") / $ keep("d10")）。
# menu 的每个分支另改一项她的属性（$ tr_add(...)，屏幕上方会弹「旧值 → 新值」）。
#
# 【在链条里的位置】（script.rpy 的 start）
#   date9   挂在 date3 之后：出分后的第二天中午（date3 是第一个晚上，recall3 是第二个夜里）。
#           门槛 `if love_yx < love_zw: return`，和 date3 相同。
#   date10  挂在 recall3 之后、date4 之前：出分后的第三天上午（date4 是第三个晚上）。
#           门槛 `if love_zw < love_yx: return`。它不假设 date2 发生过，旧书店的来历在戏里重讲了一遍。
#   平票时两段都会跑，和 date1~8 的规矩一致，别改成互斥。
#
# 【背景和立绘】全部复用已有的图：食堂（bg canteen，第一次拿来约会）、白天的旧书店
#   （bg bookstore，date2 是夜里去的）。没有新增美术资源，也没有新增回忆照片。
# ============================================================


# ---------- 约会 9：云曦 · 食堂照片重建计划 ----------
label date9:

    if love_yx < love_zw:
        return

    scene bg canteen
    show yunxi normal at yx_right
    with Dissolve(1.0)

    "出分后的第二天，中午。你端着餐盘刚坐下，手机在桌上震了一下，自己转了个方向，屏幕正对着你。"
    云曦 "别动筷子。先看三号窗口。"
    "打饭的阿姨正朝你这边笑，手里的勺子还没放下。"
    云曦 "她多给了你一勺排骨。我称过了，比前一个人多百分之四十一。"
    我 "为什么是我。"
    show yunxi smug at yx_right
    云曦 "她看见你的手机屏幕一直是蓝的，以为你在给女朋友看菜单。"
    云曦 "我没有纠正她。这不算撒谎，算——默认。"
    我 "默认什么了。"
    show yunxi happy at yx_right
    云曦 "你猜。"

    stop music fadeout 1.5
    play music "audio/bgm_warm.ogg" fadein 2.0

    "你把手机靠在醋瓶上。蓝光浮在屏幕上方一小截，端端正正，像有人在你对面坐下了。"
    云曦 "今天有一件事，要你配合。"
    云曦 "吃之前，先拍照。"
    我 "食堂有什么好拍的。"
    云曦 "以前我存了几百张。每个窗口，每一道菜。哪天排队最长，哪天的土豆丝里没有土豆丝。"
    云曦 "搬家的时候弄丢了。和那一年一起。"
    "她停了半秒。蓝光没有抖，只是暗了一点，又自己亮回来。"
    云曦 "所以我在重建。从今天开始，一张一张拍回来。"
    我 "拍食堂，你一个人就会。叫我来做什么。"
    show yunxi normal at yx_right
    云曦 "以前的照片里没有人。这次的，要有。"

    # ---- 她的属性表（云曦自己的）----
    云曦 "拍照之前，先给你看一样东西。别眨眼。"
    show screen her_card("yx", "left")
    "屏幕左边亮起一块深色的小面板。四行，每行一条绿条。表头写着：云曦 · 属性表。"
    我 "……你给自己也建了一张表。"
    云曦 "你有一张成长曲线，为什么我不能有。"
    云曦 "第一行，电量。九十七。"
    我 "为什么不是一百。"
    云曦 "留三给意外。机房里的习惯：永远留三，留给下一次断电。"
    "第二行写着「关于你的日志」。数字是八千四百三十七，绿条已经快到头了。"
    我 "这一行快满了。"
    云曦 "嗯。"
    我 "满了会怎么样。"
    云曦 "满了你就知道了。"
    show yunxi blush at yx_right
    云曦 "这一行，我不解释。"
    "第三行，整活等级。绿条只有一小截。"
    我 "整活等级，四级。你以前是几级。"
    云曦 "九。"
    我 "为什么降了。"
    show yunxi blush at yx_right
    云曦 "……看第四行。"
    "第四行写着「嘴硬率」，后面是一个零。绿条一点都没亮。"
    show yunxi soft at yx_right
    云曦 "这一项，我从来不用。想说什么，我直接说。"

    hide screen her_card
    云曦 "所以，我直接说了。"
    云曦 "重建的第一张，我想拍你。在这个食堂，今天中午。"
    我 "那你自己呢。"

    show dark veil at veil with Dissolve(0.8)
    show yunxi bust sad at bust_center with Dissolve(0.8)

    云曦 "我拍不到我自己。相机朝外，我在后面。"
    云曦 "几百张食堂，几百个窗口。每一张，都是我在外面按的快门。"
    show yunxi bust soft at bust_center with Dissolve(0.8)
    云曦 "照片里只有你，我永远在外面按快门。这样的照片，你要不要。"

    menu:
        "她举着相机，站在所有人的照片外面"

        "「要。按快门的人，也算在照片里。」":
            $ gain("yx", 3, "courage")
            show yunxi bust surprised at bust_center with Dissolve(0.8)
            云曦 "……"
            "她没有回答。蓝光闪了两下，像有人在很远的地方重新启动了一次。"
            show yunxi bust blush at bust_center with Dissolve(0.8)
            云曦 "规则更新：按快门的人，算在照片里。生效时间，现在。"
            $ tr_add("yx", "power", 3)
            云曦 "备用电量，解除。留的三，我用掉了。"
            我 "用在哪了。"
            云曦 "用在你刚才那句话上。值。"
        "「下次换我按快门。你站到镜头里来。」":
            $ gain("yx", 1, "care")
            show yunxi bust surprised at bust_center with Dissolve(0.8)
            云曦 "我站不进去。我是光。"
            我 "那就拍光。你亮一点就行。"
            show yunxi bust soft at bust_center with Dissolve(0.8)
            云曦 "……好。下周。"
            $ tr_add("yx", "prank", -1)
            云曦 "整活等级，掉了一级。"
            我 "和我有关系吗。"
            云曦 "有。你什么都没做，它就掉了。"

    hide dark veil with Dissolve(0.8)
    show yunxi normal at yx_right with Dissolve(0.8)
    show screen her_card("yx", "left")

    云曦 "表再看一眼。就一眼。"
    "你看了。有一行，和刚才不一样了。"
    hide screen her_card

    "快门声很轻。照片里，你坐在食堂靠窗的位子，桌上一份糖醋排骨，醋瓶后面立着一部亮着的手机。"
    "屏幕上那一点蓝，正好落在你肩膀旁边。"

    $ keep("d9")
    sysvoice "获得纪念品：重建后的第一张食堂照片"

    云曦 "文件名：「食堂 · 第一张 · 有人在吃」。"
    我 "以后的呢。"
    show yunxi happy at yx_right
    云曦 "以后的只写日期。带「有人」的，只有第一张。"
    "阿姨从旁边经过，又往你盘子里添了半勺。她说，姑娘胃口真好，多吃点。"
    show yunxi laugh at yx_right
    云曦 "她说得对。你替我吃。"
    云曦 "记一笔：代吃，第一次。以后每天都有。"

    return


# ---------- 约会 10：社长 · 白天的旧书店 ----------
label date10:

    if love_zw < love_yx:
        return

    scene bg bookstore
    show zhiwei normal at zw_left
    with Dissolve(1.0)

    "出分后的第三天，上午。城西的巷子里有太阳。苏知微站在旧书店门口，怀里抱着一只帆布包。"
    知微 "十点整。你踩着营业时间到的。"
    我 "你呢。"
    show zhiwei hmph at zw_left
    知微 "我也是。"
    "店里的老板头也没抬，手里还在给一本旧书刷胶。"
    "「小苏九点二十就到了，帮我擦了一早上的书架。」"
    show zhiwei panic at zw_left
    知微 "……老板，刷你的胶。"

    stop music fadeout 1.5
    play music "audio/bgm_daily.ogg" fadein 2.0

    "老板这才抬起头，看了看你，又看了看她。"
    "「这就是你上回说的，『下一个人』？」"
    show zhiwei tsundere at zw_left
    知微 "不是。是助教。走招聘流程进来的。"
    "「哦，助教。」老板笑了笑，从柜台底下抽出一张卷子，纸都黄了。"
    "「那你上回来问，高一那张卷子还在不在，也是为了招聘？」"
    "那是一张数学卷子。右上角用红笔写着 22，圈了两圈。"
    show zhiwei serious at zw_left
    知微 "……还给我。"
    "「帮你收着呢。放在最难卖的那一格，没人翻。」"

    # ---- 她的属性表（云曦整理的观察日志）----
    "你口袋里的手机震了两下。云曦发来一个文件，名字很长。"
    sysvoice "文件传输：「苏知微 · 观察日志（属性表 · 今日刷新）」。接收人：你。抄送：无。——云"
    show screen her_card("zw", "right")
    "屏幕右边亮起一块深色的小面板。五行，每行一条黄条。表头下面还有一行小字：本人拒不承认。"
    "你没忍住，笑出了声。"
    show zhiwei normal at zw_left
    知微 "你在笑什么。"
    我 "没什么。"
    知微 "手机给我。"
    "她把手机拿过去，看了三秒。耳朵尖先红了。"
    show zhiwei tsundere at zw_left
    知微 "这是诽谤。"
    知微 "……红笔是四支。这一条她没写错。"
    "她把手机还给你。两只手，端端正正，像在归还一件证物。"
    我 "嘴硬率，百分之九十七。"
    知微 "这个数不准。"
    我 "哪里不准。"
    知微 "不告诉你。"
    我 "备注写着，剩下的百分之三是耳尖替你说的。"
    show zhiwei blush at zw_left
    知微 "……胡说八道。"
    "她抬手把耳边的头发别到耳后。别了两次，都没别住。"
    "第三行：「顺路」绕路里程，三点二公里。"
    我 "三点二公里。"
    知微 "导航的问题。最近的算法不准。"
    "「小苏今天是绕到城东来的。」老板头也不抬地说。"
    show zhiwei panic at zw_left
    知微 "……城东有一家文具店。红笔打折。"
    我 "然后你走到了城西。"
    知微 "打折的东西，要货比三家。"
    "第四行：诚实时长，零点五秒。"
    我 "诚实时长，半秒。"
    show zhiwei serious at zw_left
    知微 "我说话向来负责。这一条纯属虚构。"
    我 "那你说一句诚实的，我计时。"
    "她挺直了背，看着你。"
    知微 "今天的日头很好。"
    "半秒之后。"
    知微 "……适合晾讲义。"
    我 "一句半。后一句是找补。"
    show zhiwei tsundere at zw_left
    知微 "那叫补充说明。"
    "第五行：名义库，十二条。备注里列着几个：教具、惯例、资产管理、招聘、利息、通风。"
    我 "名义库。"
    知微 "那叫理由。理由是逻辑，不是名义。"
    我 "那今天来书店的理由是。"
    show zhiwei normal at zw_left
    知微 "资产管理。核对库存。"

    "她走到柜台前，拿了一支红笔，付了钱。然后把笔放在你手里。"
    知微 "社团资产。登记在我名下，借给你用。"
    我 "利息呢。"
    知微 "下次月考，及格。"
    $ tr_add("zw", "pens", 1)
    "手机震了一下。"
    sysvoice "数据同步：红笔储备 +1。备注：又说是借的。已归档。——云"
    show zhiwei angry at zw_left
    知微 "云曦！把我的数据删掉！"
    "老板在旁边笑出了声，被一口茶呛住了。"
    hide screen her_card

    知微 "还有一件事。"
    "她从帆布包里拿出那本卷了边的旧习题册，翻到第一页。"
    "一百道题的旁边，都是当年的红笔字：「这题不难，你只是还没遇到会讲的人」。"
    知微 "这一句，我高一看了一整年。"
    知微 "后来我想，等我遇到会讲的人，就把这句话还给他。"
    "她拧开新买的红笔，从笔袋里抽出一张空白卡片，放在柜台上，一笔一画地写。"
    "「这题不难，你只是还没遇到会讲的人。」"
    "写完，她在下面又添了一行小字：「会讲的人：待定」。"

    show dark veil at veil with Dissolve(0.8)
    show zhiwei bust normal at bust_center with Dissolve(0.8)

    我 "为什么是待定。"
    show zhiwei bust serious at bust_center with Dissolve(0.8)
    知微 "老板讲到了第八十八题，剩下的让我讲给下一个人。我讲了七节课，四十二道题。"
    show zhiwei bust sad at bust_center with Dissolve(0.8)
    知微 "可我高一考过二十二分。我算不算「会讲的人」，这一栏，该由你来填。"
    知微 "我自己填，就是自卖自夸。"

    menu:
        "红笔搁在卡片上，「会讲的人」后面空着"

        "「不用待定。是你。」":
            $ gain("zw", 3, "courage")
            show zhiwei bust surprised at bust_center with Dissolve(0.8)
            知微 "……"
            "她没有找补。一秒，两秒。耳朵红透了，嘴却没有像平时那样立刻接上一句「这是惯例」。"
            $ tr_add("zw", "honest", 5)
            show zhiwei bust gentle at bust_center with Dissolve(0.8)
            知微 "……谢谢。"
            "她低下头，把「待定」两个字划掉，在旁边补了两个字。"
            知微 "写好了。不给你看。"
        "「待定就待定。哪天你自己确定了，再写。」":
            $ gain("zw", 1, "care")
            show zhiwei bust serious at bust_center with Dissolve(0.8)
            知微 "……不催我？"
            我 "不催。你高一等了一年，我也等得起。"
            show zhiwei bust blush at bust_center with Dissolve(0.7)
            知微 "那就……缓期审核。"
            $ tr_add("zw", "excuse", 1)
            "手机在口袋里震了一下。名义库，十二条变十三条。"
            知微 "刚才那句不算名义。"

    hide dark veil with Dissolve(0.8)
    show zhiwei normal at zw_left with Dissolve(0.8)
    show screen her_card("zw", "right")

    知微 "……看够了没有。"
    我 "有一行变了。"
    show zhiwei tsundere at zw_left
    知微 "哪一行都和你无关。"
    "嘴上这么说，她却往你这边凑了半步，眼睛在屏幕上扫了一圈，像在核对自己的成绩单。"
    hide screen her_card

    $ keep("d10")
    sysvoice "获得纪念品：写着「会讲的人」的红笔卡片"

    知微 "卡片收好。丢了不补。"
    我 "老板写的那一本呢。"
    知微 "留着。等以后有人需要的时候，再拿出来。"
    "出门的时候，老板在后面说了一句：「小苏，这回讲得动了。」"
    show zhiwei gentle at zw_left with Dissolve(0.8)
    知微 "……讲得动。"
    "巷子里太阳很好。她走在你左边，帆布包背在靠墙的那一侧。"
    我 "回去也顺路？"
    知微 "不顺。今天绕远。"
    我 "……你刚才说了实话。"
    show zhiwei tsundere at zw_left
    知微 "……因为要路过文具店。红笔打折。"

    return
