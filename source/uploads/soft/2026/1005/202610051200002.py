# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> ValueTrackerDemo

from manim import *
class ValueTrackerDemo(Scene):
    def construct(self):
        title = Text("ValueTracker：可插值的数值源", font="STLiti", font_size=32).to_edge(UP)
        self.add(title)
        tracker = ValueTracker(0)
        num = always_redraw(lambda: DecimalNumber(tracker.get_value(), num_decimal_places=2, font_size=60).shift(UP * 0.5))
        line = always_redraw(lambda: Line(LEFT * 4, LEFT * 4 + RIGHT * (0.01 + tracker.get_value()), color=YELLOW, stroke_width=10).shift(DOWN * 1.2))
        self.add(num, line)
        self.play(tracker.animate.set_value(5), rate_func=linear, run_time=5)
        self.wait(1)
