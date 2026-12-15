# -*- coding: utf-8 -*-
"""一个方程可以有几条路径：两个同心圆装进同一个对象。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class Rings(Scene):
    def construct(self):
        title = cn("一个方程，几条路径", 26).to_edge(UP, buff=0.26)
        two = ImplicitFunction(lambda x, y: (x ** 2 + y ** 2 - 1) * (x ** 2 + y ** 2 - 4),
                               x_range=[-7, 7], y_range=[-4, 4], color=YELLOW)
        three = ImplicitFunction(
            lambda x, y: ((x ** 2 + y ** 2 - 1) * (x ** 2 + y ** 2 - 4)
                          * (x ** 2 + y ** 2 - 9)),
            x_range=[-7, 7], y_range=[-4, 4], color=TEAL_C)
        self.play(FadeIn(title), run_time=0.8)
        self.play(Create(two), run_time=2.0)
        c1 = cap("(r²-1)(r²-4)=0", "两个因式各给一条路径，同时长出来")
        self.play(FadeIn(c1), run_time=0.4)
        self.wait(1.4)

        self.play(FadeOut(c1), FadeOut(two), run_time=0.4)
        c2 = cap("(r²-1)(r²-4)(r²-9)=0", "再乘一个因式，路径就多一条")
        self.play(Create(three), FadeIn(c2), run_time=2.2)
        self.wait(1.4)

        c3 = cap("get_all_points()", "三个圈的点都在同一个 mobject 里")
        self.play(FadeOut(c2), FadeIn(c3), run_time=0.3)
        self.play(three.animate.set_stroke(width=6), run_time=1.0)
        self.wait(1.4)
