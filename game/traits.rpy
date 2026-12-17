# ============================================================
# 她们的「属性表」—— 云曦的本机自检 & 云曦整理的「社长观察日志」
#
# 【这是什么】主角有「成长曲线」（stats.rpy），两位女主也各有一张表：
#     云曦   电量 / 关于你的日志 / 整活等级 / 嘴硬率
#     苏知微 嘴硬率 / 红笔储备 / 「顺路」绕路里程 / 诚实时长 / 名义库
#   数字跟着这一局的剧情变动（default，不跨周目），在两段单独约会里亮出来：
#     date9  scenes/dates_cards.rpy  云曦把自己的表挂在屏幕左边，逐行讲
#     date10 云曦把社长那份发到主角手机上，挂右边，社长本人拒不承认
#   两个人互为对照组：一个嘴硬率 0%%（想说什么直接说），一个 97%%（剩下 3%% 是耳尖说的）。
#
# 【剧情里怎么写】
#   $ tr_add("yx", "power", 3)         改一项并弹提示（「云曦 · 电量 97% → 100%」）
#   $ tr_add("zw", "pens", 1, quiet=True)   只改不提示
#   show screen her_card("yx", "left")  把表挂在屏幕一侧（非模态，不挡对话框，不用 call screen）
#   hide screen her_card               收起。side 写在立绘的另一边：云曦在 yx_right → "left"
#
# 【百分号】say 语句会做一次 % 格式化（renpy/exports/sayexports.py），所以台词里
#   必须写 %%，写单个 % 会抛 ValueError: incomplete format 直接崩。屏幕文字（screen 里的
#   text）不做这种转换，表上的百分号由 tr_fmt() 用 Python 拼成单个 %，别写成 %%。
# ============================================================

default tr_yx = {"power": 97, "log": 8437, "prank": 4, "stubborn": 0}
default tr_zw = {"stubborn": 97, "pens": 4, "detour": 32, "honest": 5, "excuse": 12}

init python:

    # key, 显示名, 满格值, 换算（值 ÷ div 再显示）, 单位, 一句话备注
    # 换算：绕路里程和诚实时长按十分之一存（32 → 3.2 公里，5 → 0.5 秒），这样都是整数。
    TRAITS = {
        "yx": [
            ("power", _("电量"), 100, 1, "%", _("留 3% 给意外。旧机房养成的习惯。")),
            ("log", _("关于你的日志"), 10000, 1, _("条"), _("写满一万条的时候，告诉你一件事。")),
            ("prank", _("整活等级"), 10, 1, _("级"), _("在降。不是不会了。")),
            ("stubborn", _("嘴硬率"), 100, 1, "%", _("这一项我不用。想说什么，我直接说。")),
        ],
        "zw": [
            ("stubborn", _("嘴硬率"), 100, 1, "%", _("剩下的 3% 是耳尖替她说的。")),
            ("pens", _("红笔储备"), 10, 1, _("支"), _("书包两支，抽屉一支，笔袋一支。")),
            # 满格 100 = 10 公里（初始 32 = 3.2 公里），满格必须大于初始值，否则进度条一开场就是满的
            ("detour", _("「顺路」绕路里程"), 100, 10, _("公里"), _("从她家到便利店，直线是 0.4 公里。")),
            ("honest", _("诚实时长"), 50, 10, _("秒"), _("承认之后，撑不过半秒就会找补一句「这是惯例」。")),
            ("excuse", _("名义库"), 20, 1, _("条"), _("教具 / 惯例 / 资产管理 / 招聘 / 利息 / 通风。")),
        ],
    }

    TR_TITLE = {
        "yx": (_("云曦 · 属性表"), _("本机自检 · 每天刷新 · 不对外公开（你是例外）")),
        "zw": (_("苏知微 · 观察日志"), _("云曦整理 · 未经本人同意 · 本人拒不承认")),
    }

    def _tr_row(who, key):
        for row in TRAITS[who]:
            if row[0] == key:
                return row
        return None

    def _tr_dict(who):
        return renpy.store.tr_yx if who == "yx" else renpy.store.tr_zw

    def tr_value(who, key):
        return _tr_dict(who).get(key, 0)

    def tr_name(who, key):
        return _tl(_tr_row(who, key)[1])

    def tr_note(who, key):
        return _tl(_tr_row(who, key)[5])

    def tr_title(who):
        return _tl(TR_TITLE[who][0])

    def tr_sub(who):
        return _tl(TR_TITLE[who][1])

    # 屏幕文字不做 % 转换，所以这里的百分号是 Python 拼出来的单个 %。
    def tr_fmt(who, key, v):
        row = _tr_row(who, key)
        shown = float(v) / row[3]
        if row[3] == 10:
            s = ("%.1f" % shown).rstrip("0").rstrip(".")
        else:
            s = "{:,}".format(int(shown))
        return s + _tl(row[4])

    def tr_add(who, key, n, quiet=False):
        row = _tr_row(who, key)
        cur = dict(_tr_dict(who))
        old = cur.get(key, 0)
        new = max(0, min(old + n, row[2]))
        cur[key] = new
        # 重新绑定而不是原地改：回滚（rollback）只记录变量的重新绑定
        if who == "yx":
            renpy.store.tr_yx = cur
        else:
            renpy.store.tr_zw = cur
        if not quiet and new != old:
            renpy.show_screen("st_toast", msgs=[
                st_who(who) + " · " + tr_name(who, key) + "  " +
                tr_fmt(who, key, old) + " → " + tr_fmt(who, key, new)])


# 她的属性表：挂在屏幕一侧的小面板。非模态，对话框照常往下走。
screen her_card(who, side="left"):
    zorder 60

    frame:
        if side == "left":
            xpos gui.scale(26)
        else:
            xalign 1.0
            xoffset -gui.scale(26)
        ypos gui.scale(112)
        background Solid("#0e1a24e6")
        padding (gui.scale(18), gui.scale(14))
        vbox:
            spacing gui.scale(5)
            text tr_title(who) size gui.scale(22) color "#ffd27f"
            text tr_sub(who) size gui.scale(14) color "#8aa596"
            null height gui.scale(4)
            for key, name, mx, div, unit, note in TRAITS[who]:
                $ v = tr_value(who, key)
                hbox:
                    spacing gui.scale(10)
                    yalign 0.5
                    text tr_name(who, key) size gui.scale(18) color "#fff4e0" min_width gui.scale(150)
                    bar value v range mx xsize gui.scale(190) ysize gui.scale(12) left_bar Solid("#5fd0c4" if who == "yx" else "#ffcf8a") right_bar Solid("#22323e") thumb None thumb_shadow None
                    text tr_fmt(who, key, v) size gui.scale(17) color "#c8d6cc" min_width gui.scale(80)
                hbox:
                    spacing 0
                    null width gui.scale(160)
                    text tr_note(who, key) size gui.scale(14) color "#8aa596"
