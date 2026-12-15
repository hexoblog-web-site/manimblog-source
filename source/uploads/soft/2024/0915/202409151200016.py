# -*- coding: utf-8 -*-
"""第四支：ValueTracker 当进度条，always_redraw 每帧按比例取点。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class TrackerAlongLine(Scene):
    def construct(self):
        title = cn("用 ValueTracker 接管进度 t", 26).to_edge(UP, buff=0.26)
        a = LEFT * 4.4 + DOWN * 0.3
        b = RIGHT * 4.4 + DOWN * 0.3
        line = Line(a, b, color=BLUE, stroke_width=5)
        la = cn("A", 24, BLUE).next_to(a, DOWN, buff=0.78)
        lb = cn("B", 24, BLUE).next_to(b, DOWN, buff=0.78)
        marks = VGroup()
        for x, s in ((-4.4, "0"), (0, "0.5"), (4.4, "1")):
            marks.add(Line([x, -0.46, 0], [x, -0.14, 0],
                           color=GREY_B, stroke_width=2))
            marks.add(mono(s, 16, GREY_B).next_to([x, -0.5, 0], DOWN,
                                                  buff=0.06))
        t = ValueTracker(0)
        p = always_redraw(lambda: Dot(
            line.point_from_proportion(t.get_value()), color=RED,
            radius=0.12))
        readout = always_redraw(lambda: mono(
            "t = %.2f" % t.get_value(), 26, YELLOW).to_corner(UR,
                                                              buff=0.7))
        self.play(FadeIn(title), run_time=0.5)
        self.play(Create(line), FadeIn(la, lb, marks), run_time=1.0)
        self.add(t, p)
        self.play(FadeIn(p), FadeIn(readout), run_time=0.5)

        c0 = cap("line.point_from_proportion(t.get_value())",
                 "t 只管比例，位置每帧由直线现算")
        self.play(FadeIn(c0), run_time=0.4)
        self.wait(0.6)
        self.play(t.animate.set_value(1), run_time=5.0, rate_func=linear)
        self.wait(0.5)
        self.play(FadeOut(c0), run_time=0.3)

        c1 = cap("A + t * (B - A)",
                 "实测两者误差 4.4e-16，等价写法随便挑", TEAL_C)
        self.play(FadeIn(c1), run_time=0.4)
        self.play(t.animate.set_value(0.35), run_time=1.6)
        self.wait(1.4)
