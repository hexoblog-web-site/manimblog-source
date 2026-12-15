# -*- coding: utf-8 -*-
"""显函数写不出来的曲线：心形线。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


def heart(x, y):
    return (x ** 2 + y ** 2 - 1) ** 3 - x ** 2 * y ** 3


class Heart(Scene):
    def construct(self):
        title = cn("一个 y 写不出来的曲线", 26).to_edge(UP, buff=0.26)
        g = ImplicitFunction(heart, x_range=[-2.2, 2.2], y_range=[-2.0, 2.0],
                             max_quads=1500, color=RED_C)
        g.scale(1.6)
        self.play(FadeIn(title), run_time=0.8)
        self.play(Create(g), run_time=2.6)
        c1 = cap("(x²+y²-1)³ - x²y³ = 0", "同一个 x 有两个 y，写成 f(x) 做不到")
        self.play(FadeIn(c1), run_time=0.4)
        self.wait(1.6)

        c2 = cap("max_quads=1500", "上限只决定细分走多深，轮廓不会变")
        self.play(FadeOut(c1), FadeIn(c2), run_time=0.3)
        self.play(g.animate.set_stroke(width=7), run_time=1.2)
        self.wait(1.2)

        c3 = cap("Create(g)", "它是 VMobject，动画照常吃")
        self.play(FadeOut(c2), FadeIn(c3), run_time=0.3)
        self.wait(1.6)
