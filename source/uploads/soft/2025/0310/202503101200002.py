# -*- coding: utf-8 -*-
"""use_smoothing 关掉，曲线就退回折线段。"""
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


class Smoothing(Scene):
    def construct(self):
        title = cn("平滑是后处理，不是重新采样", 26).to_edge(UP, buff=0.26)
        kw = dict(x_range=[-3, 3], y_range=[-2.4, 2.4])
        raw = ImplicitFunction(lemniscate, use_smoothing=False, color=YELLOW, **kw)
        raw.scale(1.7)
        smooth = ImplicitFunction(lemniscate, color=TEAL_C, **kw)
        smooth.scale(1.7)
        self.play(FadeIn(title), Create(smooth), run_time=2.0)
        c1 = cap("use_smoothing=True", "默认会把手柄拉圆，看上去是光滑曲线")
        self.play(FadeIn(c1), run_time=0.4)
        self.wait(1.4)

        self.play(FadeOut(c1), FadeOut(smooth), run_time=0.4)
        c2 = cap("use_smoothing=False", "关掉后露出 marching squares 的折线段")
        self.play(Create(raw), FadeIn(c2), run_time=2.0)
        self.wait(1.2)

        c3 = cap("make_smooth()", "只改贝塞尔手柄，锚点一个没动")
        self.play(FadeOut(c2), FadeIn(c3), run_time=0.3)
        self.play(raw.animate.set_stroke(width=6), run_time=1.0)
        self.wait(1.4)
