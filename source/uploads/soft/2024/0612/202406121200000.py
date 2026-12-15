# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AngleGetLines

from manim import *
class AngleGetLines(Scene):
    """Angle.get_lines() 返回构成这个角的两条线（VGroup）。
    下面把它们取出来依次高亮，验证它们就是传入的 line1 与 line2。
    """
    def construct(self):
        line1 = Line(LEFT, RIGHT, color=BLUE)
        line2 = Line(DOWN, UP, color=YELLOW)
        angle = Angle(line1, line2, radius=0.6, color=WHITE)
        lines = angle.get_lines()
        self.add(line1, line2, angle)
        self.play(Indicate(lines[0], color=RED), run_time=1.2)
        self.play(Indicate(lines[1], color=GREEN), run_time=1.2)
        self.wait(1)
