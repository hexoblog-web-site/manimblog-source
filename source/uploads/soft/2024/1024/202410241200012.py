# -*- coding: utf-8 -*-
"""MoveAlongPath：不写坐标公式，点沿椭圆路径按弧长前进。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class MoveAlongEllipse(Scene):
    def construct(self):
        title = cn("MoveAlongPath：直接沿椭圆走", 26).to_edge(
            UP, buff=0.26)
        path = Ellipse(width=7, height=3.4, color=BLUE)
        dot = Dot(color=YELLOW).move_to(path.point_from_proportion(0))
        trail = TracedPath(dot.get_center, stroke_color=YELLOW,
                           stroke_width=4)
        self.add(path, title, trail, dot)
        self.play(FadeIn(path), run_time=0.8)
        c0 = cap("MoveAlongPath(dot, path)",
                 "不用写坐标公式，点沿 path 的弧长前进")
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c0), run_time=0.3)
        self.play(MoveAlongPath(dot, path), rate_func=linear,
                  run_time=4)
        self.wait(1.0)
        c1 = cap("point_from_proportion(alpha)",
                 "源码按弧长比例取点，rate_func=linear 匀速", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.5)
        self.play(FadeOut(c1), run_time=0.3)
