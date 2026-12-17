# ============================================================
# scenes/after_school.rpy —— 「放学后」四段：恋爱 + 属性的支线
#
# 【这里是什么】属性面板（stats.rpy）的剧情来源。四段都很短，全部不设路线门槛，
# 两条线的玩家都会看到；每段只有一个 menu，两个选项分别涨「勇气」和「体贴」。
#
#   label aft1   第 2 课后的深夜（接 clue1，同一个夜晚）：云曦第一次把「成长曲线」
#                摊给主角看，顺便教玩家打开属性面板。
#   label aft2   第 4 课后的第二天放学（接 recall2）：社长逐张看草稿纸。台词按
#                「严谨」高低分三档——改过的题留没留痕迹，她都看在眼里。
#   label aft3   期末考试日的清晨（接 clue3，在 pre7 的早餐摊之前）：天台日出。
#                云曦念临场参数，按属性高低分支。两个选项对两位女主等重。
#   label aft4   出分夜（接 finale 的云迹弹窗之后）：成绩单的背面。按占满格比例
#                最高的一项属性给出不同的总结。
#
# 【好感口径】aft1 给云曦 +2 / +1，aft2 给社长 +2 / +1，aft3 两人各 +1，
#   所以无论怎么选，route_now() 的相对高低最多只差 1，不会把路线锁死。
# 【时间线】aft1 是特训第二晚的后半夜，不能出现第二天以后的事；
#   aft2 结尾正好接 pre5 的夜摊；aft3 只能写「六点多的天台」，不能出现成绩；
#   aft4 不能拆火漆信（第二部才拆）。
# 【装链位置】script.rpy 的 start：clue1 → aft1 → pre3；recall2 → aft2 → pre5；
#   clue3 → aft3 → pre7；finale → aft4 → date3。
# ============================================================


# ---------- 放学后 1：成长曲线（第 2 课后的深夜）----------
label aft1:

    scene bg room night
    show yunxi normal at yx_right
    with Dissolve(1.0)

    "那一圈蓝光亮了整夜。你关了灯躺下，又爬起来——总觉得屋里还有一个人没睡。"
    我 "云曦。"
    云曦 "在。响应时间，零点一秒。"
    云曦 "睡不着的不止你一个。所以——给你看样东西。"
    "屏幕暗了一格，随后铺开一张深色的面板。一行一行，像晚自习室里依次亮起的灯。"
    云曦 "你的成长曲线。这七天你做过的每一道题，我都记了账。"
    我 "……你连这个都记？"
    show yunxi smug at yx_right
    云曦 "第一次尝试就答对的，记一次「斜率」。那是你变快的速度。"
    云曦 "看了提示才答对、或者错了一次才改对的，记一次「严谨」。那是你不糊弄自己的程度。"
    云曦 "斜率说明你学得快，严谨说明你站得稳。两个都要有，缺一个，曲线都会在某个地方断掉。"
    我 "听起来像在批改我。"
    云曦 "是在表扬你。七天前，你连「变化率」三个字都不肯念出声。"

    show dark veil at veil with Dissolve(0.8)
    show yunxi bust normal at bust_center with Dissolve(0.8)

    我 "那下面两行是什么？勇气……还有体贴。"
    show yunxi bust blush at bust_center with Dissolve(0.8)
    云曦 "……自定义字段。"
    我 "谁定义的？"
    云曦 "我。"
    云曦 "有些东西，卷面分数测不出来。比如你把最后一口饭留给别人，比如你敢不敢把一句话说到最后一个字。"
    云曦 "我想把它们也记下来。名字是我起的，算法保密。"
    我 "记下来做什么？"
    show yunxi bust normal at bust_center with Dissolve(0.8)
    云曦 "等这七天结束，你会想知道自己走了多远。到那时候，分数只占半张纸。"

    menu:
        "蓝光在面板边缘轻轻晃了一下，像在等你打分"

        "「那把我现在的心率也记上。」":
            $ gain("yx", 2, "courage")
            show yunxi bust surprised at bust_center with Dissolve(0.8)
            云曦 "……读取失败。数据溢出。"
            我 "你刚才说，你响应时间是零点一秒。"
            show yunxi bust blush at bust_center with Dissolve(0.8)
            云曦 "那条记录已被我删掉了。连同刚才这一条。"
        "「你也该给自己建一张，别只记别人。」":
            $ gain("yx", 1, "care")
            show yunxi bust happy at bust_center with Dissolve(0.8)
            云曦 "我的面板？上面只有一行。"
            云曦 "「今天，也还在这里。」……够了，够长了。"

    hide dark veil with Dissolve(0.8)
    show yunxi normal at yx_right with Dissolve(0.8)

    "她把面板收成屏幕角落里一个小小的按钮。"
    云曦 "想看的时候，点「属性」，或者按 P。我随叫随到——它也是。"
    云曦 "现在去睡。明天中午要默写公式表，我需要一个斜率大于零的人。"
    "你躺回床上。蓝光暗下去之前，你好像听见她很小声地补了一句——"
    show yunxi soft at yx_right
    云曦 "……今晚这一行，记在我的面板上。"

    return


# ---------- 放学后 2：社长的草稿纸（第 4 课后的第二天放学）----------
label aft2:

    stop music fadeout 1.5
    play music "audio/bgm_study.ogg" fadein 2.0

    scene bg classroom
    show zhiwei normal at zw_left
    with Dissolve(1.0)

    "第二天的社团教室。社长把你这四天的草稿纸摊了一桌，一张一张地翻，翻得很慢。"
    知微 "别站着。坐。"
    知微 "我看的不是对错——对错云曦已经记了。我看的是你写步骤的样子。"

    # 三档台词看的是「严谨」：改过的题有没有把错的那一步留下来。
    if st_rigor >= 6:
        show zhiwei gentle at zw_left
        知微 "改过的地方，你把原来的划掉了，没有擦。"
        知微 "留着错的那一步，才知道自己对在哪里。这个习惯，很少有人第一天就懂。"
        我 "……因为你说过，错的那一步比对的那九步值钱。"
        show zhiwei happy at zw_left
        知微 "我说过的话，你居然记得。那就更不能撕了。"
    elif st_rigor >= 2:
        show zhiwei normal at zw_left
        知微 "有几道题，你第一遍写错了，第二遍改对了。改的痕迹很乱，但是没有跳步。"
        知微 "乱没关系。乱，说明你是在自己想，不是在背我的板书。"
    else:
        show zhiwei serious at zw_left
        知微 "这四页，干净得过分。"
        知微 "要么你全对——云曦说不是；要么，你把写错的那几步撕掉了。"
        知微 "以后别撕。错的那一步，比对的那九步值钱。"

    "她把最后一张放平，指尖在纸角上按了一下，像是给这道题盖了个章。"
    知微 "严谨不是天生的。它是一道题一道题攒出来的。"

    show dark veil at veil with Dissolve(0.8)
    show zhiwei bust normal at bust_center with Dissolve(0.8)

    知微 "还有一件事。和数学无关。"
    知微 "你最近做题的时候，会自己小声念口诀。从第四课开始才有的。"
    我 "……不好吗？"
    show zhiwei bust blush at bust_center with Dissolve(0.8)
    知微 "很好。只是——我讲课的时候，会分心。"
    知微 "这属于教学事故。责任人，是你。"

    menu:
        "社长的手指在教案夹的边上敲了一下，等着你接话"

        "「那以后，我只在你面前念。」":
            $ gain("zw", 2, "courage")
            show zhiwei bust panic at bust_center with Dissolve(0.8)
            知微 "你、你知道这句话在合同里叫什么吗。"
            我 "不知道。"
            show zhiwei bust tsundere at bust_center with Dissolve(0.8)
            知微 "叫补充条款。我没有答应……也没有拒绝。"
        "「那我小声一点，不吵你讲课。」":
            $ gain("zw", 1, "care")
            show zhiwei bust gentle at bust_center with Dissolve(0.8)
            知微 "不用。"
            知微 "我是说——不用改。我不缺那一点专心，缺的是有人真的在学。"

    hide dark veil with Dissolve(0.8)
    show zhiwei normal at zw_left with Dissolve(0.8)

    "她把一张新的草稿纸推到你面前，顺手把桌上的旧纸摞整齐，抱进怀里。"
    知微 "这些我先拿去归档。资产管理，惯例。"
    我 "那些不是废纸吗？"
    show zhiwei tsundere at zw_left
    知微 "……废纸也分是谁写的。走吧，夜摊要开了。"
    "她锁上教室的门。你口袋里的手机亮了一下。"
    sysvoice "数据同步：社长今天的耳尖温度比平均值高 1.4 度。已归档。——云"
    show zhiwei angry at zw_left
    知微 "云曦！把我的数据删掉！"

    return


# ---------- 放学后 3：天台的日出（考试日清晨）----------
label aft3:

    scene bg rooftop dawn
    show yunxi normal at yx_right
    with Dissolve(1.0)

    "出门比平时早了二十分钟。云曦说今天走另一条路——她算过，天台的日出是六点零三分。"
    "天台上只有风。楼下的早餐摊刚支起来，豆浆的蒸汽比人先到。"
    云曦 "临场参数，我只念一遍。你听完就当没听见。"
    云曦 "斜率：[st_slope]。严谨：[st_rigor]。"
    云曦 "翻译一下：你比自己以为的学得快，也比自己以为的站得稳。"

    if st_slope >= st_rigor:
        云曦 "考卷上别急着写第一遍。你的问题是太快，不是不会。"
    else:
        云曦 "考卷上别怕改。改过的题，最后都站在你这边。"

    if st_courage >= 3:
        show yunxi happy at yx_right
        云曦 "勇气：[st_courage]。你以前不敢举手，现在敢在社长面前把一句话说到最后一个字。"
    else:
        云曦 "勇气：[st_courage]。……这项涨得最慢。不过没关系，考卷不考这个。"

    if st_care >= 3:
        show yunxi soft at yx_right
        云曦 "体贴：[st_care]。这一项是我自己加的。你总把最后半杯豆浆留给别人。"
    else:
        show yunxi normal at yx_right
        云曦 "体贴：[st_care]。记着，社长也一夜没睡。"

    show dark veil at veil with Dissolve(0.8)
    show yunxi bust normal at bust_center with Dissolve(0.8)

    我 "那你呢？你的面板上有几行？"
    show yunxi bust blush at bust_center with Dissolve(0.8)
    云曦 "……一行。今天新增了一个字段。"
    云曦 "「想被你相信。」"

    menu:
        "太阳从楼群后面升起来，先照亮了她那一边"

        "「考完试，我第一个告诉你。」":
            $ gain([("yx", 1), ("zw", 1)], "courage")
            show yunxi bust happy at bust_center with Dissolve(0.8)
            云曦 "已记录。时间戳：六点零二分。这一行我会置顶。"
            云曦 "顺便——下楼以后，也跟社长说一句「我准备好了」。她刷新了一晚上你的面板，比我刷得还勤。"
        "「先下去吧。社长在下面等着，豆浆要凉了。」":
            $ gain([("yx", 1), ("zw", 1)], "care")
            show yunxi bust soft at bust_center with Dissolve(0.8)
            云曦 "……这就是「体贴」涨得比你勇气快的原因。"
            云曦 "走吧。今天我在最后一排。你抬头就能看见我。"

    hide dark veil with Dissolve(0.8)
    # 半身像走的是 "yunxi" 这个 tag：她先一步离开，必须 hide，不然会挂在楼梯口糊住 pre7。
    hide yunxi with Dissolve(0.8)

    "她先一步从楼梯口的光里消失。你下到一楼时，早餐摊的队伍已经排开了，豆浆还冒着热气。"

    return


# ---------- 放学后 4：成绩单的背面（出分夜）----------
label aft4:

    scene bg room night
    show yunxi normal at yx_right
    with Dissolve(1.0)

    "蓝光慢慢稳了下来。云曦把那行进度条收起，换了一副语气——像把一道题翻到了背面。"
    云曦 "今晚先到这里。我再给你看另一道题——已经算完的那道。"
    "屏幕上又铺开那张深色的面板。七天前的那个点和今晚的这个点，连成一条往上走的线。"
    $ st_top_key = st_top()

    if st_top_key == "slope":
        show yunxi happy at yx_right
        云曦 "最高的一项是斜率。第一次就答对的题，比你以为的多。"
        云曦 "社长会说你有天赋。其实是你在第一课以后，每天都在练——这个我有记录。"
    elif st_top_key == "rigor":
        show yunxi normal at yx_right
        云曦 "最高的一项是严谨。你的线不是一路向上的，它有过拐点。"
        云曦 "每一次你把错的那一步留下来，线就往上翘了一点。我最喜欢这种线。"
    elif st_top_key == "courage":
        show yunxi blush at yx_right
        云曦 "最高的一项是勇气。这项是我自己加的。"
        云曦 "它的意思是：有几次，你把一句话说到了最后一个字。"
    else:
        show yunxi soft at yx_right
        云曦 "最高的一项是体贴。算法保密。"
        云曦 "只能告诉你，它和分数没有关系，和你把最后半杯豆浆留给了谁，有关系。"

    show yunxi normal at yx_right
    云曦 "好感那两行我就不念了。你自己看。"
    我 "……这也要归档？"
    云曦 "尤其是这一项。它是我唯一算不出下一步的变量。"

    sysvoice "『云曦说你又在看面板。别看了，去睡。明天还有明天。——苏』"
    我 "……她怎么知道？"
    show yunxi laugh at yx_right
    云曦 "数据共享协议。她嘴上说不看，其实今晚刷新了十一次。"
    show yunxi soft at yx_right
    云曦 "晚安。这一页，我会一直留着。"

    "（这张成长曲线已经归档。想再看的时候，按「属性」或者 P 键。）"

    return
