# -*- coding: utf-8 -*-
"""x_range 的第三个数是采样步长，决定折线有多粗。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class SampleStep(Scene):
    def construct(self):
        title = cn("采样多密，折线就多贴曲线", 26).to_edge(UP, buff=0.26)
        ax = Axes(x_range=[0, 6, 1], y_range=[-1.4, 1.4, 1],
                  x_length=9.2, y_length=3.4, tips=False,
                  axis_config={"stroke_width": 2, "color": GREY_B})
        ax.shift(UP * 0.3)
        f = lambda x: np.sin(3 * x)
        self.play(FadeIn(title), Create(ax), run_time=1.2)

        c1 = cap("x_range=[0, 6, 0.6]", "11 个采样点，点之间只能拉直线")
        coarse = ax.plot(f, x_range=[0, 6, 0.6], use_smoothing=False,
                         color=ORANGE, stroke_width=4)
        dots = VGroup(*[Dot(ax.c2p(t, f(t)), radius=0.055, color=ORANGE)
                        for t in np.arange(0, 6.001, 0.6)])
        self.play(Create(coarse), FadeIn(c1), run_time=1.7)
        self.play(LaggedStart(*[GrowFromCenter(d) for d in dots],
                              lag_ratio=0.08), run_time=1.0)
        self.wait(0.8)

        c2 = cap("x_range=[0, 6, 0.02]", "301 个采样点，才看得出是正弦")
        dense = ax.plot(f, x_range=[0, 6, 0.02], color=TEAL, stroke_width=4)
        self.play(FadeOut(c1), FadeOut(dots), run_time=0.3)
        self.play(Create(dense), FadeIn(c2), run_time=1.9)
        self.wait(1.2)

        c3 = cap("x_range=[0, 6]", "不写步长：按刻度 1/10 取点，共 60 个")
        self.play(FadeOut(c2), FadeIn(c3), run_time=0.4)
        self.wait(1.6)
