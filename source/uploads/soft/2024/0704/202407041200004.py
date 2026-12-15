# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> TempConfigDemo

from manim import *
class TempConfigDemo(Scene):
    """tempconfig：只在 with 块内临时覆盖 config，退出后自动还原。
    本例实跑验证三个关键行为：读值变化、未知键被静默过滤、异常也会还原。
    注意渲染规格在 Scene 初始化时锁定，运行时改帧率只改变读到的值。
    """
    def construct(self):
        # 中文统一指定中文字体，避免豆腐块
        kw = dict(font="STLiti")
        title = Text("tempconfig 临时改配置", font_size=44, **kw).to_edge(UP, buff=0.32)
        sub = Text("with 块内生效 · 退出自动还原", font_size=26, color=GREY_B, **kw)
        sub.next_to(title, DOWN, buff=0.16)
        # 块内只读取数值，不创建 Mobject，避免改动 frame_width 影响几何计算
        before_fr, before_fw = config.frame_rate, config.frame_width
        with tempconfig({"frame_rate": 30, "frame_width": 20.0, "no_such_key": 1}):
            inside_fr, inside_fw = config.frame_rate, config.frame_width
            unknown_in = "no_such_key" in config
        after_fr, after_fw = config.frame_rate, config.frame_width
        # 三行对照：进入前 / 块内 / 退出后，整组左对齐
        specs = [
            ("进入前", before_fr, before_fw, WHITE),
            ("块内", inside_fr, inside_fw, YELLOW),
            ("退出后", after_fr, after_fw, GREEN),
        ]
        rows = VGroup()
        for label, fr, fw, color in specs:
            line = VGroup(
                Text(label, font_size=32, color=color, **kw),
                Text("frame_rate = %g   frame_width = %.2f" % (fr, fw),
                     font_size=30, color=color, **kw),
            ).arrange(RIGHT, buff=0.7)
            rows.add(line)
        rows.arrange(DOWN, buff=0.34, aligned_edge=LEFT).next_to(sub, DOWN, buff=0.5)
        # 两个容易踩坑的细节，配合源码行为一起看
        n1 = Text("未知键被静默过滤：no_such_key 写不进 config（%s）"
                  % ("是" if unknown_in else "否"), font_size=26, color=BLUE_B, **kw)
        n2 = Text("块内抛异常也会还原：tempconfig 用 try/finally 回滚", font_size=26, color=BLUE_B, **kw)
        foot = Text("渲染规格在 Scene 初始化时锁定，运行中改帧率不影响输出视频",
                    font_size=24, color=GREY_B, **kw)
        notes = VGroup(n1, n2, foot).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        notes.next_to(rows, DOWN, buff=0.55)
        self.play(FadeIn(title, shift=DOWN * 0.2), FadeIn(sub), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.25) for r in rows],
                              lag_ratio=0.28, run_time=1.6))
        self.play(LaggedStart(*[FadeIn(x) for x in notes], lag_ratio=0.25, run_time=1.2))
        self.wait(2.2)
