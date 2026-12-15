# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> NumberLineLength

from manim import *
import numpy as np
def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)
def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)
class NumberLineLength(Scene):
    def construct(self):
        self.add(head("NumberLine：length 控制显示长度", "length / unit_size"))
        l1 = NumberLine(x_range=[-5, 5, 1], length=2).shift(UP * 1.8)
        l2 = NumberLine(x_range=[-5, 5, 1], length=5).shift(UP * 0.1)
        l3 = NumberLine(x_range=[-5, 5, 1], length=8).shift(DOWN * 1.7)
        l2.add_numbers(font_size=20)
        l3.add_numbers(font_size=20)
        self.add(Text("length = 2", font="Consolas", font_size=19, color=GREY_A).next_to(l1, LEFT))
        self.add(Text("length = 5", font="Consolas", font_size=19, color=GREY_A).next_to(l2, LEFT))
        self.add(Text("length = 8", font="Consolas", font_size=19, color=GREY_A).next_to(l3, LEFT))
        self.play(LaggedStart(Create(l1), Create(l2), Create(l3), lag_ratio=0.35), run_time=3.4)
        self.play(FadeIn(foot("x_range 相同，length 越大刻度越稀疏展开")), run_time=0.4)
        self.wait(1.8)
