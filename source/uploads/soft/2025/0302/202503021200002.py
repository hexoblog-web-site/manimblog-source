# -*- coding: utf-8 -*-
"""TracedPath 自带 updater，构造后直接 add 就动。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class BuiltinTrace(Scene):
    def construct(self):
        title = cn("不用手写 updater 的 TracedPath", 26).to_edge(UP, buff=0.26)
        pivot = Dot(RIGHT * 2.4, color=GREY_B, radius=0.07)
        dot = Dot(LEFT * 0.6, color=YELLOW, radius=0.11)
        trace = TracedPath(dot.get_center, stroke_color=BLUE_C,
                           stroke_width=3.2)
        self.add(trace, pivot, dot)
        self.play(FadeIn(title), run_time=0.6)

        self.play(Rotating(dot, angle=PI, about_point=pivot.get_center(),
                           run_time=3.0, rate_func=linear))
        self.play(dot.animate.shift(UP * 1.6), run_time=1.2)
        self.play(dot.animate.shift(LEFT * 2.4), run_time=1.2)
        self.wait(0.5)
        c0 = cap("TracedPath(dot.get_center)",
                 "构造时就装好了 updater，add 进去即可", BLUE_C)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("stroke_color / dissipating_time",
                 "颜色和消散时间都在构造时指定", YELLOW)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c1), FadeOut(title), run_time=0.5)
