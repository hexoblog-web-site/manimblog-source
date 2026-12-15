# -*- coding: utf-8 -*-
"""use_smoothing 只改手柄，点太少时会把折角吹成碗。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class SmoothingCorner(Scene):
    def construct(self):
        title = cn("平滑改的是手柄，不是采样", 26).to_edge(UP, buff=0.26)
        ax = Axes(x_range=[-1, 1, 0.5], y_range=[-0.05, 1.05, 0.25],
                  x_length=8.6, y_length=4.4, tips=False,
                  axis_config={"stroke_width": 2, "color": GREY_B})
        ax.shift(UP * 0.1)
        f = lambda x: abs(x)
        self.play(FadeIn(title), Create(ax), run_time=1.2)

        c1 = cap("use_smoothing=False", "只有 3 个采样点，拐角是尖的")
        jag = ax.plot(f, x_range=[-1, 1, 1], use_smoothing=False,
                      color=YELLOW, stroke_width=5)
        dots = VGroup(*[Dot(ax.c2p(t, f(t)), radius=0.075, color=YELLOW)
                        for t in (-1, 0, 1)])
        self.play(Create(jag), FadeIn(c1), run_time=1.3)
        self.play(LaggedStart(*[GrowFromCenter(d) for d in dots],
                              lag_ratio=0.12), run_time=0.7)
        self.wait(0.8)

        c2 = cap("use_smoothing=True", "同样 3 个点，折角被吹成碗形")
        smo = ax.plot(f, x_range=[-1, 1, 1], color=TEAL, stroke_width=5)
        self.play(FadeOut(c1), run_time=0.3)
        self.play(Create(smo), FadeIn(c2), run_time=1.8)
        self.wait(1.0)

        c3 = cap("x_range=[-1, 1, 0.05]", "点给到 41 个，平滑只剩一点圆角")
        dense = ax.plot(f, x_range=[-1, 1, 0.05], color=BLUE_B,
                        stroke_width=4)
        self.play(FadeOut(c2), run_time=0.3)
        self.play(FadeOut(smo), FadeOut(jag), FadeOut(dots),
                  Create(dense), FadeIn(c3), run_time=1.6)
        self.wait(1.0)

        c4 = cap("make_smooth()", "调的是相邻手柄的朝向，采样点一个没多")
        self.play(FadeOut(c3), FadeIn(c4), run_time=0.4)
        self.wait(1.5)
