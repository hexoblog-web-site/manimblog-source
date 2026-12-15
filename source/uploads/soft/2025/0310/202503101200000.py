# -*- coding: utf-8 -*-
"""采样区间直接当画面坐标，想贴坐标轴得自己过 p2c。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ScreenCoords(Scene):
    def construct(self):
        title = cn("它把采样区间当成画面坐标", 26).to_edge(UP, buff=0.26)
        bare = ImplicitFunction(lambda x, y: x ** 2 + y ** 2 - 4,
                                x_range=[-7, 7], y_range=[-4, 4], color=YELLOW)
        bare.move_to(LEFT * 3.4 + UP * 0.3)
        ax = Axes(x_range=[-4, 4], y_range=[-4, 4], x_length=5.0, y_length=5.0,
                  tips=False, axis_config={"stroke_color": GREY_B})
        ax.move_to(RIGHT * 3.2 + UP * 0.3)
        p0, p1 = ax.c2p(-4, -4), ax.c2p(4, 4)
        fitted = ImplicitFunction(
            lambda X, Y: (lambda d: d[0] ** 2 + d[1] ** 2 - 4)(ax.p2c([X, Y, 0])),
            x_range=[p0[0], p1[0]], y_range=[p0[1], p1[1]], color=TEAL_C)
        self.play(FadeIn(title), FadeIn(ax), run_time=1.0)
        self.play(Create(bare), run_time=1.4)

        c1 = cap("x_range=[-7, 7], y_range=[-4, 4]", "半径 2 是画面单位，圈不和刻度对齐")
        self.play(FadeIn(c1), run_time=0.4)
        self.wait(1.4)

        c2 = cap("ax.p2c([X, Y, 0])", "先在函数里把画面点换回数据点，才对得上轴")
        self.play(FadeOut(c1), FadeIn(c2), run_time=0.3)
        self.play(Create(fitted), run_time=1.6)
        self.wait(1.4)

        c3 = cap("x_range=[p0[0], p1[0]]", "采样区间取自坐标轴两个角，半径才是 2 个刻度")
        self.play(FadeOut(c2), FadeIn(c3), run_time=0.3)
        self.wait(1.6)
