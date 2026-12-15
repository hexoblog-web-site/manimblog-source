# -*- coding: utf-8 -*-
"""discontinuities 与 dt：断点左右各让开一点，避免假连线。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class GapCut(Scene):
    def construct(self):
        title = cn("正切函数的断点要自己告诉它", 26).to_edge(UP, buff=0.26)

        def tan_curve(t):
            return np.array([t - PI, 0.35 * np.tan(t), 0.0])

        kw = dict(t_range=(0, TAU, 0.02), use_smoothing=False,
                  stroke_width=3)
        wrong = ParametricFunction(tan_curve, color=RED, **kw).shift(LEFT * 3.3)
        right = ParametricFunction(tan_curve, color=TEAL,
                                   discontinuities=[PI / 2, 3 * PI / 2],
                                   dt=0.1, **kw)
        right.shift(RIGHT * 3.3)

        lw = VGroup(mono("no discontinuities", 18, RED),
                    cn("必然画出一条假竖线", 16, RED)).arrange(
                        DOWN, buff=0.06).move_to(LEFT * 3.3 + DOWN * 2.0)
        lr = VGroup(mono("discontinuities=[PI/2, 3PI/2]", 17, TEAL),
                    mono("dt=0.1", 17, TEAL),
                    cn("断点两侧各让开一点", 16, TEAL)).arrange(
                        DOWN, buff=0.05).move_to(RIGHT * 3.3 + DOWN * 2.0)

        self.play(FadeIn(title), run_time=0.6)
        self.play(Create(wrong), FadeIn(lw), run_time=1.8)
        self.play(Create(right), FadeIn(lr), run_time=1.8)
        c0 = cap("dt = 0.1", "只是断点容差，不参与导数计算", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("discontinuities = [PI/2, 3*PI/2]",
                 "切线断开的位置必须手工给出", TEAL)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c1), FadeOut(title), run_time=0.5)
