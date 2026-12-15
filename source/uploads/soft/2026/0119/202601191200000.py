# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> NumberLineStep

from manim import *
import numpy as np
def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)
def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)
class NumberLineStep(Scene):
    def construct(self):
        self.add(head("NumberLine：x_range 步长与刻度", "x_range=[start, end, step]"))
        l1 = NumberLine(x_range=[-6, 6, 1], length=9).shift(UP * 1.5)
        l2 = NumberLine(x_range=[-6, 6, 2], length=9).shift(DOWN * 1.5)
        l1.add_numbers(font_size=20)
        l2.add_numbers(font_size=20)
        self.add(Text("step = 1", font="Consolas", font_size=19, color=GREY_A).next_to(l1, LEFT))
        self.add(Text("step = 2", font="Consolas", font_size=19, color=GREY_A).next_to(l2, LEFT))
        self.play(Create(l1), run_time=2.2)
        self.play(Create(l2), run_time=2.2)
        self.play(FadeIn(foot("第三个分量决定主刻度间隔，也决定 add_numbers 的标注")), run_time=0.4)
        self.wait(1.4)
