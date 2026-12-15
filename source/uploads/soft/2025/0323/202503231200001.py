# -*- coding: utf-8 -*-
"""动线带着弧和标签一起走。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class MovingArm(Scene):
    def construct(self):
        title = cn("线一动，弧和标签要跟着重算", 26).to_edge(UP, buff=0.26)
        o = LEFT * 2.6 + DOWN * 2.0
        l1 = Line(o, o + RIGHT * 6.6, color=BLUE_B, stroke_width=4)
        k = ValueTracker(35.0)
        self.play(FadeIn(title), Create(l1), run_time=1.0)

        l2 = always_redraw(lambda: Line(
            o, o + 3.3 * np.array([np.cos(k.get_value() * DEGREES),
                                   np.sin(k.get_value() * DEGREES), 0]),
            color=TEAL, stroke_width=4))
        arc = always_redraw(lambda: Angle(l1, l2, radius=1.4, color=YELLOW,
                                          stroke_width=4))
        lab = always_redraw(lambda: Text(
            "θ", font_size=44, color=YELLOW).move_to(
            arc.point_from_proportion(0.5)
            + (arc.point_from_proportion(0.5) - o) * 0.32))
        self.play(FadeIn(l2), Create(arc), FadeIn(lab), run_time=1.4)

        c1 = cap("always_redraw(lambda: Angle(...))", "每帧重建一次弧，位置永远跟着两条线")
        self.play(FadeIn(c1), run_time=0.4)
        self.wait(0.6)

        c2 = cap("k.animate.set_value(120)", "把动线从 35° 抬到 120°")
        self.play(FadeOut(c1), FadeIn(c2), run_time=0.3)
        self.play(k.animate.set_value(120), run_time=3.0, rate_func=smooth)
        self.wait(0.6)

        c3 = cap("k.animate.set_value(300)", "转过 180° 以后，弧自动改走另一侧")
        self.play(FadeOut(c2), FadeIn(c3), run_time=0.3)
        self.play(k.animate.set_value(300), run_time=3.4, rate_func=smooth)
        self.wait(1.4)
