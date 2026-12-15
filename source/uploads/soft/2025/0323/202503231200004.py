# -*- coding: utf-8 -*-
"""把角度值实时读出来，标注跟着走。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ValueReadout(Scene):
    def construct(self):
        title = cn("角度值也能挂上更新器", 26).to_edge(UP, buff=0.26)
        o = LEFT * 2.6 + DOWN * 2.2
        l1 = Line(o, o + RIGHT * 6.0, color=BLUE_B, stroke_width=4)
        k = ValueTracker(30.0)
        self.play(FadeIn(title), Create(l1), run_time=1.0)

        l2 = always_redraw(lambda: Line(
            o, o + 3.9 * np.array([np.cos(k.get_value() * DEGREES),
                                   np.sin(k.get_value() * DEGREES), 0]),
            color=TEAL, stroke_width=4))
        arc = always_redraw(lambda: Angle(l1, l2, radius=1.15, color=YELLOW,
                                          stroke_width=4))
        read = always_redraw(lambda: mono(
            "%.1f°" % Angle(l1, l2).get_value(degrees=True), 40, YELLOW
        ).move_to(RIGHT * 4.3 + UP * 1.4))
        self.play(FadeIn(l2), Create(arc), FadeIn(read), run_time=1.2)

        c1 = cap("Angle(l1, l2).get_value(degrees=True)", "每次重建都重新量一遍，读数不会滞后")
        self.play(FadeIn(c1), run_time=0.4)
        self.wait(0.8)

        c2 = cap("k.animate.set_value(170)", "一路扫到 170°，读数连续变化")
        self.play(FadeOut(c1), FadeIn(c2), run_time=0.3)
        self.play(k.animate.set_value(170), run_time=3.2, rate_func=smooth)
        self.wait(0.8)

        c3 = cap("k.animate.set_value(280)", "越过 180°，弧改走左侧，读数继续涨")
        self.play(FadeOut(c2), FadeIn(c3), run_time=0.3)
        self.play(k.animate.set_value(280), run_time=2.8, rate_func=smooth)
        self.wait(1.6)
