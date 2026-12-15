# -*- coding: utf-8 -*-
"""支0：move_to 是直线补间，不是路径运动——只走起终点连线。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class LinearMove(Scene):
    def construct(self):
        title = cn("move_to：直线补间，不是沿路径", 26).to_edge(UP, buff=0.26)
        start, end = LEFT * 4 + DOWN * 2, RIGHT * 4 + UP * 2
        # 画一条弯路做对照
        bend = VMobject(color=GREY_B)
        bend.set_points_as_corners([start, UP * 2, end])
        self.play(FadeIn(title), run_time=0.5)
        self.play(Create(Line(start, end, color=BLUE_C)), run_time=1.0)
        self.play(Create(bend), run_time=1.0)
        c0 = cap("dot.animate.move_to(end)",
                 "只走起点→终点的直线，弯路完全不参与", YELLOW_C)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.2)

        dot = Dot(start, color=YELLOW_C, radius=0.11)
        self.play(FadeIn(dot), run_time=0.4)
        self.play(dot.animate.move_to(end), run_time=2.0)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("line vs bend",
                 "蓝线是轨迹；灰弯路只是参照物", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.6)
