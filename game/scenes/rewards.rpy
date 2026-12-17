# ============================================================
# 课后奖励（reward）：每一课的题目全部做完之后的一段小剧情。
#
# 【在哪里】script.rpy 的每个 lesson 末尾，`call review_wrong` 之后
#   `call reward(N) from _call_reward_N`（N = 1~7）。先清错题本，再发奖励。
# 【怎么分档】看这一课的「首答」情况：每道题不看提示、第一次尝试就答对才算数。
#   全部一次答对 → 云曦 / 社长的好感 +3，开头台词走「最高档」；
#   否则          → 好感 +2，开头台词走「普通档」。
#   两档只有好感数字和开头几句不同，后面的奖励内容一样。
#   ⚠不能用 last_wrong 判断：它只记「两次都没做对」的题，错一次再改对的题不在里面，
#   而那些题也不算首答全对。真正的算法见下面 reward(n) 开头（math_core.rpy 的
#   practice 在每课第一批题之前记下 rw_base_first / rw_base_total）。
# 【怎么选】每课一个 menu：和云曦 / 和社长一起度过课后时间，选项内容各课不同
#   （见下面 7 段）。选谁就给谁涨好感：$ rw_gain("yx") / $ rw_gain("zw")。
# 【纪念品】每段奖励留下一件纪念品，$ keep("rNa") 收进 persistent.keeps，
#   属性面板上显示「纪念品 n / 18」（14 件课后奖励 + date7~date10 各 1 件）。
#   纪念品跨周目保留，换一周目也能接着收集。
# 【想加一课的奖励】① 在 reward(n) 里加一段 if n == 8；② 写 menu 的两个选项和
#   两个分支；③ 分支里写 $ rw_gain + $ keep；④ stats.rpy 的 KEEP_TOTAL 加 2；
#   ⑤ script.rpy 里挂 call reward(8)；⑥ 跑 i18n 管线（见 i18n.rpy 顶部）。
# ============================================================

default rw_perfect = False
default rw_miss = 0
# 开课时的累计值（math_core.rpy 的 practice 在每课第一批题之前写入），课尾用差值算这一课
default rw_base_first = 0
default rw_base_total = 0

init python:

    # 课后奖励的好感：这一课全部一次答对 +3，否则 +2。
    def rw_gain(who):
        gain(who, 3 if rw_perfect else 2)


label reward(n):

    # 这一课的首答情况：first_try_correct 只在「不看提示、第一次尝试就答对」时 +1，
    # total_questions 每道正式题 +1；两个数开课时起点的差值，就是这一课的题数和一次答对的题数。
    # 错题重做（drill_mode）不改这两个数，所以放在 review_wrong 之后算也不受影响。
    $ rw_done = total_questions - rw_base_total
    $ rw_first = first_try_correct - rw_base_first
    $ rw_perfect = (rw_done > 0 and rw_first >= rw_done)
    $ rw_miss = max(0, rw_done - rw_first)

    if n == 2 or n == 5:
        scene bg study night
    else:
        scene bg classroom
    show yunxi happy at yx_right
    show zhiwei normal at zw_left
    with Dissolve(0.6)

    if n == 1:
        sysvoice "课后奖励：每课做完题，可以选一个人一起度过课后时间。首答全对的话，好感会多涨一点。"

    if rw_perfect:
        sysvoice "第 [n] 课 · 首答全对。课后奖励：最高档。"
        云曦 "结算完毕：首答全对，零错题。今天的奖励，我按最高档发放。"
        知微 "一次都没错。那我也不好意思只说一句「不错」。"
    else:
        sysvoice "第 [n] 课 · 有 [rw_miss] 道题没能一次答对。课后奖励：普通档。"
        云曦 "结算完毕：[rw_miss] 道题没能一次答对，这次不是满分首答。奖励照常发放。"
        知微 "没能一次答对的题，今晚不用再想。先歇一会儿，再回家。"

    # ---------- 第 1 课：变化率与切线 ----------
    if n == 1:

        云曦 "第一课结束。按人类惯例，现在该吃点东西。我算过了，你今天少了一顿早餐。"
        知微 "板书我先不擦。想抄的人，粉笔在讲台上。"

        menu:
            "第一课下课后，你想怎么过"

            "和云曦去食堂，补上那顿早餐":
                $ rw_gain("yx")
                $ keep("r1a")
                scene bg canteen
                show yunxi happy at yx_right
                with Dissolve(0.8)
                "食堂的早餐窗口还没关。云曦替你排到了最后一屉里的小笼包，自己和窗口的蒸汽合了个影。"
                云曦 "第一颗数据点。采集时间：上午八点四十分。变量：你在。"
                我 "这算什么数据。"
                show yunxi blush at yx_right
                云曦 "「在一起的时间」的第一格。以后哪一天这一格往下掉，我就把它调出来看。"
                sysvoice "获得纪念品：第一颗数据点"

            "留下来，和社长把板书抄完":
                $ rw_gain("zw")
                $ keep("r1b")
                scene bg classroom
                show zhiwei normal at zw_left
                with Dissolve(0.8)
                "教室里只剩你们两个。她把板书擦掉一半，又停下了手。"
                知微 "割线那几行你自己抄。切线那几行我重写一遍，写得慢一点，你看清楚它是怎么躺到曲线上去的。"
                "粉笔灰落在她的袖口上。她写一步，回头看你一眼，确认你跟上了，才写下一步。"
                知微 "抄完这一页，第一课才算真的下课。……粉笔，放回讲台。"
                sysvoice "获得纪念品：第一课的板书"

    # ---------- 第 2 课：导数的定义 ----------
    elif n == 2:

        云曦 "第二课结束。检测到你的血糖偏低，室外温度也偏低。这两个问题，可以用同一个东西解决。"
        知微 "解析今晚不讲了。有一件事比它重要。"

        menu:
            "晚自习结束了，你想怎么过"

            "跟云曦去小吃街，买一个烤红薯":
                $ rw_gain("yx")
                $ keep("r2a")
                scene bg street food
                show yunxi happy at yx_right
                with Dissolve(0.8)
                "夜摊的炉子里冒着白气。云曦挑了一个最大的烤红薯，郑重地放进你手里。"
                云曦 "我不吃。但我采到了你捧着它的手温：上升了四度。这叫间接取暖。"
                我 "你绕了这么大一个圈子，就是想让我吃口热的。"
                show yunxi smug at yx_right
                云曦 "不对。这是一个实验：一个只能无限逼近你的人，到底能逼近到多近。"
                "她说着往你这边挪了半步。又半步。炉火把她的影子拉得很长。"
                sysvoice "获得纪念品：小吃街的烤红薯"

            "留下来，让社长在笔记本上写下第一句批注":
                $ rw_gain("zw")
                $ keep("r2b")
                scene bg study night
                show zhiwei normal at zw_left
                with Dissolve(0.8)
                "晚自习室里只剩你们这一盏灯。社长翻开你的笔记本，从第一页看了起来。"
                知微 "定义那一段，你写对了。但写得像背书。"
                "她拿起红笔，在页边写了一行小字，写得比批卷子的时候慢得多。"
                知微 "以后每次卡住，就翻回这一页。这句话我只写一次，不重复。"
                "你凑过去看：「这一步，你比当年的我快。」"
                sysvoice "获得纪念品：笔记本上的第一句红笔批注"

    # ---------- 第 3 课：基本公式表 ----------
    elif n == 3:

        云曦 "第三课结束，公式表已经入账。检测到最优复习方式：抽卡片。检测到最优对手：我。"
        知微 "中午了。公式可以下午再背，饭不能下午再吃。"

        menu:
            "午休时间，你想和谁一起过"

            "和云曦来一场公式卡片对决":
                $ rw_gain("yx")
                $ keep("r3a")
                scene bg classroom
                show yunxi smug at yx_right
                with Dissolve(0.8)
                "云曦把公式表切成一张张卡片。她没有手，卡片却在她面前排得整整齐齐。"
                云曦 "规则：我出公式，你说名字；你出名字，我背公式。输的人要回答一个问题。"
                "十轮之后，你赢了六轮。她盯着最后一轮的结果看了很久。"
                show yunxi blush at yx_right
                云曦 "……最后一题，我故意慢了零点三秒。愿赌服输，你问吧。"
                我 "为什么故意输。"
                show yunxi surprised at yx_right
                云曦 "检测到说谎……好吧。因为赢了的人，会想再玩一次。"
                sysvoice "获得纪念品：公式卡片的战绩表"

            "和社长去食堂吃午饭":
                $ rw_gain("zw")
                $ keep("r3b")
                scene bg canteen
                show zhiwei normal at zw_left
                with Dissolve(0.8)
                "食堂里人还很多。社长端着两份饭在角落坐下，把其中一份里的大排拨到了你的盘子里。"
                知微 "中午背公式，效率最低。脑子和胃，一次只能专心一个。"
                我 "那你自己怎么一边吃一边看我的错题本。"
                show zhiwei tsundere at zw_left
                知微 "……我是社长。社长的脑子和胃，是分开管理的。"
                "她说完，把错题本合上，推到一边。那顿饭，她比平时多坐了二十分钟。"
                sysvoice "获得纪念品：食堂角落的那顿午饭"

    # ---------- 第 4 课：四则运算 ----------
    elif n == 4:

        云曦 "第四课结束。检测到一个结论：加法和乘法，在小吃街上做效果最好。"
        知微 "放学之前，到讲台来一下。有一本书，要借给你。"

        menu:
            "放学后，你想和谁一起过"

            "和云曦去小吃街，验证一遍乘法":
                $ rw_gain("yx")
                $ keep("r4a")
                scene bg street food
                show yunxi happy at yx_right
                with Dissolve(0.8)
                "云曦买了两串糖葫芦，一串塞进你手里。"
                云曦 "实验：一个人吃一串，快乐记作一。两个人一起吃，按加法应该是二。"
                我 "实测呢。"
                show yunxi blush at yx_right
                云曦 "实测是……我的算法乱了。反正比二大。"
                "她低头咬了一口糖葫芦，没有再报数。晚风把糖纸吹得哗哗响。"
                sysvoice "获得纪念品：小吃街的糖葫芦"

            "留下来，翻社长借你的那本旧习题集":
                $ rw_gain("zw")
                $ keep("r4b")
                scene bg classroom
                show zhiwei normal at zw_left
                with Dissolve(0.8)
                "讲台上放着一本厚厚的习题集，封皮磨得发白。她把它推到你面前。"
                知微 "大学用的。上面有我的字。四则运算那一章我做了三遍，每一遍都错在同一道题上。"
                我 "社长也会一道题错三遍？"
                show zhiwei hmph at zw_left
                知微 "所以别拿「我笨」当借口。笨就多练，练到不错为止。借你一周，下周还我。"
                "扉页上的名字写得端端正正：苏知微。你第一次看清这三个字的笔画。"
                sysvoice "获得纪念品：社长借出一周的习题集"

    # ---------- 第 5 课：链式法则 ----------
    elif n == 5:

        云曦 "第五课结束，链式法则已经装进你的工具箱。接下来，我给你看一条更长的链。"
        知微 "今天不讲新东西。你留一下，我给你看一样我备了很久的东西。"

        menu:
            "回家之前，你想听谁把这一天讲完"

            "回家看云曦排的那条日程链":
                $ rw_gain("yx")
                $ keep("r5a")
                scene bg room night
                show yunxi normal at yx_right
                with Dissolve(0.8)
                "回到家，屏幕自己亮了。云曦把这七天的日程排成一条链，一环扣着一环。"
                云曦 "周一的你代入周二的你，再代入周三的你，一层套一层，最里面那个是考试那天的你。"
                云曦 "链式法则的意思是：最外面那一环只动一点点，最里面那一环就会动很多。"
                show yunxi soft at yx_right
                云曦 "所以这七天，你每天多做一道题，考试那天的你就会变得很不一样。"
                我 "有多不一样。"
                show yunxi blush at yx_right
                云曦 "保密。出分那天，你自己看。"
                sysvoice "获得纪念品：七天的日程链"

            "留下来听社长讲那七份讲义":
                $ rw_gain("zw")
                $ keep("r5b")
                scene bg study night
                show zhiwei normal at zw_left
                with Dissolve(0.8)
                "社长把七份讲义在桌上首尾相接，排成一排。每一份的开头，都接着上一份的最后一个例题。"
                知微 "这不是七个知识点，是一根链条。我备了三个月，就怕中间断掉一环。"
                我 "哪一环最容易断。"
                show zhiwei serious at zw_left
                知微 "第五环。所以第五课的讲义，我写得最厚。"
                "她把手按在第五份讲义上，指尖轻轻敲了两下，像在确认它还在。"
                知微 "你今天走过了这一环。剩下的，我陪你走完。"
                sysvoice "获得纪念品：首尾相接的七份讲义"

    # ---------- 第 6 课：隐函数 · 高阶导数 · 切线 ----------
    elif n == 6:

        云曦 "第六课结束，只剩最后一课了。检测到你的紧张指数偏高。建议：做点别的事。"
        知微 "明天就是最后一课。今晚什么都别想，先把今天讲的东西消化掉。"

        menu:
            "最后一课的前一晚，你想和谁一起过"

            "回家听云曦讲「写不出来的关系」":
                $ rw_gain("yx")
                $ keep("r6a")
                scene bg room night
                show yunxi normal at yx_right
                with Dissolve(0.8)
                "台灯下，云曦在草稿纸上画了一个圈，把两个点圈在里面。"
                云曦 "有的关系写不成 y = f(x)。两个变量各占一边，谁也不肯挪到另一边去。"
                云曦 "可它们一直在等号两边。一个动，另一个就跟着动。这叫隐函数。"
                我 "你在说数学吗。"
                show yunxi blush at yx_right
                云曦 "我在说数学。……顺便也在说我们。你动一下，我就跟着动一下。可我写不出来。"
                "她把那张草稿纸折好，压在你的台灯底下。"
                sysvoice "获得纪念品：画着隐函数的草稿纸"

            "留下来，让社长比一比你的两张草稿":
                $ rw_gain("zw")
                $ keep("r6b")
                scene bg classroom
                show zhiwei normal at zw_left
                with Dissolve(0.8)
                "社长把你第一课的草稿和今天的草稿并排放在一起。"
                知微 "成绩是一阶导数，进步的快慢是二阶导数。我看的，一直是后面这个。"
                "她用红笔在两张纸的末尾各画了一个小箭头。一个朝上，另一个朝上得更陡。"
                知微 "七天前你在这里，今天你在这里。箭头越来越陡。这就是我当初回来接手数学社的原因。"
                sysvoice "获得纪念品：两个朝上的箭头"

    # ---------- 第 7 课：期末测验 ----------
    elif n == 7:

        云曦 "期末测验结束，答案已封存，晚上九点才解锁。在那之前，建议你彻底关机两个小时。"
        知微 "卷子我收上去了。九点之前谁也不许对答案，包括我。"

        menu:
            "考完试到出分之间的这段时间，你想和谁一起等"

            "和云曦去便利店，买一支雪糕":
                $ rw_gain("yx")
                $ keep("r7a")
                scene bg store
                show yunxi happy at yx_right
                with Dissolve(0.8)
                "便利店的冰柜前，云曦研究了很久，最后替你挑了一支最便宜的雪糕。"
                云曦 "数据：考完试的人，幸福感和雪糕的价格无关，和有没有人陪着吃有关。"
                我 "那你也来一支。"
                show yunxi smug at yx_right
                云曦 "我不吃。我在做对照实验：看你吃。实验结果：看的人比吃的人更高兴。"
                "九点之前，谁也没有提分数。雪糕开始化了，她比你先发现。"
                sysvoice "获得纪念品：出分之前的雪糕"

            "留下来，把第一张草稿纸从社长那里领回来":
                $ rw_gain("zw")
                $ keep("r7b")
                scene bg classroom
                show zhiwei normal at zw_left
                with Dissolve(0.8)
                "教室里空了。社长把卷子摞好，从讲桌的抽屉里拿出一张旧草稿纸，推到你面前。"
                我 "这是……我第一课的草稿。"
                知微 "归档到今天，到期了。拿回去，和这次测验的草稿放在一起。"
                "她顿了顿，把眼镜往上推了推。"
                知微 "两张纸中间隔着七天。九点以后你自己看，这两张纸之间隔着多远。"
                sysvoice "获得纪念品：归档了七天的第一张草稿"

    return
