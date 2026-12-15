# -*- coding: utf-8 -*-
"""函数不透明：get_point_from_function 把参数 t 换成实点。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class PointLookup(Scene):
    def construct(self):
        title = cn("曲线上那个点，是怎么找到的", 26).to_edge(UP, buff=0.26)

        def spiral(t):
            r = 0.34 * t
            return np.array([r * np.cos(3 * t), r * np.sin(3 * t), 0.0])

        curve = ParametricFunction(spiral, t_range=(0, 2.6 * PI, 0.01),
                                   color=TEAL, stroke_width=3).shift(DOWN * 0.3)

        tracker = ValueTracker(0.0)
        dot = always_redraw(lambda: Dot(
            curve.get_point_from_function(tracker.get_value()) + DOWN * 0.3,
            color=YELLOW, radius=0.1))
        probe = always_redraw(lambda: Line(
            ORIGIN + DOWN * 0.3,
            curve.get_point_from_function(tracker.get_value()) + DOWN * 0.3,
            color=YELLOW, stroke_width=1.5, stroke_opacity=0.4))

        tdisp = always_redraw(lambda: mono(
            "t = %.2f" % tracker.get_value(), 20, YELLOW).to_corner(UR, buff=0.55))

        self.play(FadeIn(title), Create(curve), run_time=1.5)
        self.play(FadeIn(dot), FadeIn(probe), FadeIn(tdisp), run_time=0.5)
        self.play(tracker.animate.set_value(2.6 * PI), run_time=4.5,
                  rate_func=linear)
        self.wait(0.7)
        c0 = cap("curve.get_point_from_function(t)",
                 "直接调用你写的那个函数，不查点表", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c0), FadeOut(title), run_time=0.5)
