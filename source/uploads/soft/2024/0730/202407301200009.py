# -*- coding: utf-8 -*-
"""支1：MoveAlongPath 沿圆周；源码用 point_from_proportion(rate_func(alpha))。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class CirclePath(Scene):
    def construct(self):
        title = cn("MoveAlongPath：真正沿路径走", 26).to_edge(UP, buff=0.26)
        circle = Circle(radius=2.2, color=BLUE_C)
        dot = Dot(circle.get_start(), color=YELLOW_C, radius=0.12)
        self.play(FadeIn(title), run_time=0.5)
        self.play(Create(circle), run_time=1.2)
        self.play(FadeIn(dot), run_time=0.4)
        c0 = cap("MoveAlongPath(dot, circle)",
                 "path 必须是 VMobject", YELLOW_C)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.0)
        self.play(MoveAlongPath(dot, circle), run_time=3.0)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("point_from_proportion(rate_func(alpha))",
                 "源码按弧长取点：alpha 是弧长比例", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.6)
