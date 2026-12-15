# -*- coding: utf-8 -*-
"""断点：不点名就给你一条竖线，点名后断开。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class DiscontinuityGap(Scene):
    def construct(self):
        title = cn("断点要自己点名", 26).to_edge(UP, buff=0.26)
        ax = Axes(x_range=[-3, 3, 1], y_range=[-6, 6, 2],
                  x_length=8.6, y_length=4.2, tips=False,
                  axis_config={"stroke_width": 2, "color": GREY_B})
        ax.shift(UP * 0.2)
        f = lambda x: (x ** 2 - 2) / (x ** 2 - 4)
        self.play(FadeIn(title), Create(ax), run_time=1.2)

        c1 = cap("discontinuities=None", "跨过 ±2 的两段被连成一条竖线")
        bad = ax.plot(f, x_range=[-3, 3, 0.13], color=RED, stroke_width=3.5)
        self.play(Create(bad), FadeIn(c1), run_time=1.9)
        self.wait(1.0)

        c2 = cap("discontinuities=[-2, 2], dt=0.1",
                 "在断点前后各让出 dt，两段各自收尾")
        good = ax.plot(f, x_range=[-3, 3, 0.13], discontinuities=[-2, 2],
                       dt=0.1, color=TEAL, stroke_width=3.5)
        self.play(FadeOut(c1), FadeOut(bad), run_time=0.35)
        self.play(Create(good), FadeIn(c2), run_time=1.9)
        self.wait(0.9)

        c3 = cap("dt=0.45", "dt 是缺口半宽，不是采样步长")
        wide = ax.plot(f, x_range=[-3, 3, 0.13], discontinuities=[-2, 2],
                       dt=0.45, color=ORANGE, stroke_width=3.5)
        self.play(FadeOut(c2), FadeOut(good), run_time=0.35)
        self.play(Create(wide), FadeIn(c3), run_time=1.8)
        self.wait(1.4)
