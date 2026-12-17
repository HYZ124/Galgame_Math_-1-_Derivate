# ============================================================
# 属性与好感面板 —— 云曦给主角建的「成长曲线」
#
# 【这是什么】把玩家已经做过的事记成四项属性，再加上两位女主的好感：
#     斜率 st_slope    每道题第一次尝试就答对，+1（math_core.rpy 的 do_problem）
#     严谨 st_rigor    看了提示后答对、或错一次后改对，+1（同上）
#     勇气 st_courage  在感情戏里直接回应对方，+1（dates/devotion 的 A 分支、结课菜单、after_school）
#     体贴 st_care     在感情戏里替对方着想，+1（dates/devotion 的 B 分支、结课菜单、after_school）
#   好感就是原来的 love_yx / love_zw，没有另起一套数值，只是现在能在面板上看见。
#   好感本身没有上限（路线只比两人高低），面板上的进度条按一局可达的最大值 LOVE_MAX 计。
#   属性只涨不跌，每项有自己的满格值 ST_CAP；档位名借函数的性质：
#   发散 < 有界 < 连续 < 可导 < 光滑。
#
# 【剧情里怎么写】
#   $ gain("yx", 2, "courage")               云曦好感 +2、勇气 +1（第三项可省略）
#   $ gain([("yx", 1), ("zw", 1)], "care")   两人各 +1（两人必须等重，见 bridge.rpy 头部）
#   $ stat_add("rigor")                      只涨属性
#   剧情里加好感一律走 gain()，不要直接写 love_yx += ：直接加不会弹提示。
#   做题里的涨属性由 do_problem 调 stat_add(..., quiet=True)，不弹提示，免得打扰答题。
# 【面板】快捷栏「属性」按钮或 P 键 → screen status_panel。第一次介绍在
#   scenes/after_school.rpy 的 aft1。台词里用 [st_slope] 这类插值直接引用属性。
# 【纪念品】课后奖励（scenes/rewards.rpy，14 件）和四段单独约会（scenes/dates_more.rpy 的
#   date7 / date8、scenes/dates_cards.rpy 的 date9 / date10，各 1 件）各留下一件纪念品，
#   剧情里写 $ keep("r1a") 这样的 id 就收进 persistent.keeps。
#   persistent.keeps。它是跨周目的收藏（和回忆相册一样不随新周目清空），
#   面板最后一行显示「纪念品 n / KEEP_TOTAL」。
# ============================================================

default st_slope = 0
default st_rigor = 0
default st_courage = 0
default st_care = 0

init python:

    ST_CAP = {"slope": 40, "rigor": 20, "courage": 8, "care": 8}
    ST_KEYS = ("slope", "rigor", "courage", "care")
    # 纪念品总数：r1a~r7a（和云曦）、r1b~r7b（和社长）、d7~d10（四段单独约会各一件）。加减纪念品时同步改这里。
    KEEP_TOTAL = 18

    def keep(k):
        seen = set(persistent.keeps or [])
        if k not in seen:
            seen.add(k)
            persistent.keeps = seen
    # 好感在原作里没有上限（路线只比两人相对高低）。这里的数是一局里单人理论上
    # 能达到的最大值，只用来画进度条：同一个 menu 只能选一个分支，按最大的那一支
    # 统计，menu 之外的好感全部计入。数值由 scripts/love_max.py 扫描得到，
    # 改动好感分支后要重新跑一遍并更新这里。
    LOVE_MAX = {"yx": 82, "zw": 86}

    def st_value(key):
        return getattr(renpy.store, "st_" + key, 0)

    # 显示名、说明、档位。`_()` 打标记，`_tl()` 立刻查表（原因见 defines.rpy 的 _tl 注释）。
    def st_name(key):
        return _tl({
            "slope": _("斜率"),
            "rigor": _("严谨"),
            "courage": _("勇气"),
            "care": _("体贴"),
        }[key])

    def st_rank(key, v):
        names = [_("发散"), _("有界"), _("连续"), _("可导"), _("光滑")]
        return _tl(names[min(v * 5 // ST_CAP[key], 4)])

    def st_who(who):
        return _tl(_("云曦") if who == "yx" else _("苏知微"))

    def _st_bump(key, n):
        v = max(0, min(st_value(key) + n, ST_CAP[key]))
        setattr(renpy.store, "st_" + key, v)

    def _st_toast(msgs):
        if msgs:
            renpy.show_screen("st_toast", msgs=list(msgs))

    def stat_add(key, n=1, quiet=False):
        _st_bump(key, n)
        if not quiet:
            _st_toast([st_name(key) + " +" + str(n)])

    def gain(who, n, stat=None):
        # who 写 "yx" / "zw"，或者写 [("yx", 1), ("zw", 1)] 一次给两个人。
        pairs = [(who, n)] if isinstance(who, str) else list(who)
        msgs = []
        for w, k in pairs:
            if w == "yx":
                renpy.store.love_yx += k
            else:
                renpy.store.love_zw += k
            msgs.append(st_who(w) + " " + _tl(_("好感")) + " +" + str(k))
        if stat:
            _st_bump(stat, 1)
            msgs.append(st_name(stat) + " +1")
        _st_toast(msgs)

    def st_top():
        # 占满格比例最高的一项；全为 0 时按顺序返回 slope
        best, ratio = "slope", -1.0
        for key in ST_KEYS:
            r = float(st_value(key)) / ST_CAP[key]
            if r > ratio:
                best, ratio = key, r
        return best


# 浮动提示：涨好感 / 涨属性时在屏幕上方停 2.6 秒，连续触发时只显示最新的一条。
screen st_toast(msgs):
    zorder 150

    frame:
        xalign 0.5
        yalign 0.08
        background Solid("#0e1a24e6")
        padding (gui.scale(22), gui.scale(12))
        vbox:
            spacing gui.scale(2)
            for m in msgs:
                text m size gui.scale(22) color "#ffd27f" xalign 0.5

    timer 2.6 action Hide("st_toast")


# 属性面板：P 键或快捷栏「属性」打开，合上用按钮、P 或 Esc。
screen status_panel():
    modal True
    zorder 200

    add Solid("#05090fd9")

    frame:
        xalign 0.5
        yalign 0.5
        background Solid("#0e1a24")
        padding (gui.scale(44), gui.scale(30))
        vbox:
            spacing gui.scale(8)

            text _("成长曲线") size gui.scale(34) color "#ffd27f" xalign 0.5
            text _("云曦替你建的档案。数字是结果，不是原因。") size gui.scale(18) color "#8aa596" xalign 0.5

            null height gui.scale(10)
            for key in ST_KEYS:
                $ v = st_value(key)
                hbox:
                    spacing gui.scale(14)
                    yalign 0.5
                    text st_name(key) size gui.scale(24) color "#fff4e0" min_width gui.scale(110)
                    bar value v range ST_CAP[key] xsize gui.scale(430) ysize gui.scale(16) left_bar Solid("#5fd0c4") right_bar Solid("#22323e") thumb None thumb_shadow None
                    text (str(v) + " / " + str(ST_CAP[key]) + "　" + st_rank(key, v)) size gui.scale(20) color "#c8d6cc" min_width gui.scale(200)

            null height gui.scale(10)
            text _("好感") size gui.scale(24) color "#ffd27f"
            for who, col in (("yx", "#8fdcff"), ("zw", "#ffcf8a")):
                $ v = love_yx if who == "yx" else love_zw
                hbox:
                    spacing gui.scale(14)
                    yalign 0.5
                    text st_who(who) size gui.scale(24) color col min_width gui.scale(110)
                    bar value v range LOVE_MAX[who] xsize gui.scale(430) ysize gui.scale(16) left_bar Solid(col) right_bar Solid("#22323e") thumb None thumb_shadow None
                    text (str(v) + " / " + str(LOVE_MAX[who])) size gui.scale(20) color "#c8d6cc" min_width gui.scale(200)

            null height gui.scale(10)
            text _("纪念品") size gui.scale(24) color "#ffd27f"
            $ keep_n = len(persistent.keeps or [])
            hbox:
                spacing gui.scale(14)
                yalign 0.5
                text _("跨周目") size gui.scale(20) color "#8aa596" min_width gui.scale(110)
                bar value keep_n range KEEP_TOTAL xsize gui.scale(430) ysize gui.scale(16) left_bar Solid("#c79bf2") right_bar Solid("#22323e") thumb None thumb_shadow None
                text (str(keep_n) + " / " + str(KEEP_TOTAL)) size gui.scale(20) color "#c8d6cc" min_width gui.scale(200)

            null height gui.scale(14)
            textbutton _("合上（P）") action Hide("status_panel") xalign 0.5

    key "game_menu" action Hide("status_panel")
    key "K_p" action Hide("status_panel")
