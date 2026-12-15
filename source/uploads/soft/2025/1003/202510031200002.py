# -*- coding: utf-8 -*-
# 177 例一：在坐标轴上画正弦与余弦（Axes.plot）
# 渲染：manim -qh -r 1920,1080 --fps 60 <本文件> SinCosOnAxes

from manim import *
import numpy as np


def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)


class SinCosOnAxes(Scene):
    def construct(self):
        self.add(head("显函数：正弦与余弦", "Axes.plot / FunctionGraph"))
        ax = Axes(x_range=[-3.5, 7, 1], y_range=[-1.8, 1.8, 1],
                  x_length=9.4, y_length=3.9,
                  axis_config={"color": GREY_B, "include_numbers": True,
                               "font_size": 18})
        ax.shift(DOWN * 0.25)

        sin_g = ax.plot(np.sin, x_range=[-3.2, 6.6], color=BLUE, stroke_width=5)
        cos_g = ax.plot(np.cos, x_range=[-3.2, 6.6], color=RED, stroke_width=5)

        l_sin = MathTex(r"\sin x", color=BLUE).scale(0.7).next_to(ax.c2p(PI / 2, 1.0), UP, buff=0.18)
        l_cos = MathTex(r"\cos x", color=RED).scale(0.7).next_to(ax.c2p(2 * PI, 1.0), UP, buff=0.18)

        self.play(Create(ax), run_time=1.2)
        self.play(Create(sin_g), run_time=2.0)
        self.play(FadeIn(l_sin), run_time=0.4)
        self.play(Create(cos_g), run_time=2.0)
        self.play(FadeIn(l_cos), run_time=0.4)
        self.play(FadeIn(foot("曲线落在 ax 的数据坐标里，刻度由坐标轴负责")), run_time=0.5)
        self.wait(1.8)
