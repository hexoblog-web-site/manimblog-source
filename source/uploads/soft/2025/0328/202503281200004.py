# -*- coding: utf-8 -*-
"""同样的 lambda，裸曲线画在画面坐标，ax 版本先过 c2p。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class TwoCoords133(Scene):
    def construct(self):
        title = cn("同一组坐标，两种落点", 26).to_edge(UP, buff=0.26)

        def heart(t):
            r = 1 - np.cos(t)
            return np.array([r * np.cos(t), r * np.sin(t), 0.0])

        kw = dict(t_range=(0, TAU, 0.02), color=TEAL, stroke_width=3)
        ax = Axes(x_range=[-2, 2, 1], y_range=[-2, 2, 1],
                  x_length=5.2, y_length=5.2, tips=False,
                  axis_config={"stroke_width": 1.5, "color": GREY_B}).shift(LEFT * 3.2)
        curve_ax = ax.plot_parametric_curve(heart, **kw)
        self.play(FadeIn(title), Create(ax), run_time=1.1)
        self.play(Create(curve_ax), run_time=1.6)

        naked = ParametricFunction(heart, t_range=(0, TAU, 0.02),
                                   color=ORANGE, stroke_width=3)
        naked.scale(1.25).shift(RIGHT * 3.2)
        frame = Square(side_length=5.2, color=GREY_B, stroke_width=1.5).shift(RIGHT * 3.2)
        dot_ax = ax.c2p(0, 0)
        probe_ax = Dot(dot_ax, color=YELLOW, radius=0.08)
        probe_raw = Dot(RIGHT * 3.2, color=YELLOW, radius=0.08)
        self.play(Create(frame), Create(naked), FadeIn(probe_ax),
                  FadeIn(probe_raw), run_time=1.6)

        la = VGroup(mono("ax.plot_parametric_curve", 17, TEAL),
                    cn("返回值当数据坐标，先过 c2p", 15, TEAL)).arrange(
                        DOWN, buff=0.05).move_to(LEFT * 3.2 + DOWN * 2.55)
        lb = VGroup(mono("ParametricFunction", 17, ORANGE),
                    cn("返回值直接当画面坐标", 15, ORANGE)).arrange(
                        DOWN, buff=0.05).move_to(RIGHT * 3.2 + DOWN * 2.55)
        self.play(FadeIn(la), FadeIn(lb), run_time=0.6)
        c0 = cap("ax.c2p(0, 0) == LEFT*3.2",
                 "同一个零点，左右落点差一整个坐标系", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c0), FadeOut(title), run_time=0.5)
