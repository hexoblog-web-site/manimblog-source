# -*- coding: utf-8 -*-
"""shift 是相对位移，同一个向量给三次就叠三次。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ShiftAdds(Scene):
    def construct(self):
        title = cn("shift 给的是相对位移", 26).to_edge(UP, buff=0.3)
        sq = Square(side_length=1.3, color=BLUE_C, fill_opacity=0.22)
        sq.shift(DOWN * 1.4)
        dot = Dot(ORIGIN, radius=0.05, color=YELLOW)
        read = always_redraw(lambda: VGroup(
            mono("center", 16, GREY_B),
            mono("(%.1f, %.1f)" % (sq.get_center()[0], sq.get_center()[1]),
                 24, YELLOW),
        ).arrange(DOWN, buff=0.12).to_corner(UR, buff=0.7))
        self.add(read)
        self.play(FadeIn(title), Create(sq), FadeIn(dot), run_time=1.0)

        c1 = cap("shift(UP * 1.8)", "从下方出发，抬一次越过原点")
        self.play(FadeIn(c1), run_time=0.4)
        self.play(sq.animate.shift(UP * 1.8), run_time=1.2)
        self.wait(0.8)

        c2 = cap("shift(UP * 1.8)", "同一个向量再来一次，位移翻倍")
        self.play(FadeOut(c1), FadeIn(c2), run_time=0.3)
        self.play(sq.animate.shift(UP * 1.8), run_time=1.2)
        self.wait(0.8)

        c3 = cap("shift(RIGHT * 1.6 + UP * 0.5)", "两个方向一起给，先相加再落点")
        self.play(FadeOut(c2), FadeIn(c3), run_time=0.3)
        self.play(sq.animate.shift(RIGHT * 1.6 + UP * 0.5), run_time=1.4)
        self.wait(1.2)
