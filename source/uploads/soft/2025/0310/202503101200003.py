# -*- coding: utf-8 -*-
"""min_depth 调不出差别：初始格子多细，细分都会自己补回来。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


def lemniscate(x, y):
    return (x ** 2 + y ** 2) ** 2 - 2 * (x ** 2 - y ** 2)


class Coarse(Scene):
    def construct(self):
        title = cn("min_depth 调不出差别", 26).to_edge(UP, buff=0.26)
        kw = dict(x_range=[-3, 3], y_range=[-2.4, 2.4])
        low = ImplicitFunction(lemniscate, min_depth=1, color=ORANGE, **kw)
        low.scale(1.7)
        low.set_stroke(width=9)
        high = ImplicitFunction(lemniscate, min_depth=5, color=TEAL_C, **kw)
        high.scale(1.7)
        high.set_stroke(width=3)
        self.play(FadeIn(title), Create(low), run_time=1.8)
        c1 = cap("min_depth=1", "初始格子只有 4 个，线画得粗一些好认")
        self.play(FadeIn(c1), run_time=0.4)
        self.wait(1.4)

        c2 = cap("min_depth=5", "初始格子 1024 个，细线压在同一条曲线上")
        self.play(FadeOut(c1), FadeIn(c2), run_time=0.3)
        self.play(Create(high), run_time=1.8)
        self.wait(1.2)

        c3 = cap("744 / 714", "锚点数只差百分之四，轮廓看不出区别")
        self.play(FadeOut(c2), FadeIn(c3), run_time=0.3)
        self.play(low.animate.set_stroke(width=3), run_time=1.6)
        self.wait(1.4)
