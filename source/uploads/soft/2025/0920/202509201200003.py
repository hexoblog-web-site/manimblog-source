# -*- coding: utf-8 -*-
# 174 例一：最小可用的旋转变色 Animation
# 渲染：manim -qh -r 1920,1080 --fps 60 <本文件> RotateColorBasic

from manim import *


def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=19, color=YELLOW).next_to(t, DOWN, buff=0.12)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font="STLiti", font_size=21, color=YELLOW).to_edge(DOWN, buff=0.42)


class RotateAndColor(Animation):
    """旋转的同时做颜色插值：一个 Animation 干两件事。"""

    def __init__(self, mobject, angle=TAU, start_color=BLUE,
                 end_color=RED, about_point=None, **kwargs):
        self.angle = angle
        self.start_color = start_color
        self.end_color = end_color
        self.about_point = about_point
        super().__init__(mobject, **kwargs)

    def interpolate_mobject(self, alpha):
        # 每帧都从「起点快照」重算，否则旋转会一帧帧累积
        self.mobject.become(self.starting_mobject)

        center = self.about_point
        if center is None:
            center = self.starting_mobject.get_center()
        self.mobject.rotate(alpha * self.angle, about_point=center)

        col = interpolate_color(self.start_color, self.end_color, alpha)
        self.mobject.set_color(col)


class RotateColorBasic(Scene):
    def construct(self):
        self.add(head("旋转变色：一个 Animation 干两件事",
                      "RotateAndColor / interpolate_mobject"))

        sq = Square(side_length=2.0, color=BLUE).set_fill(BLUE, opacity=0.55)
        sq.move_to(LEFT * 3.0 + UP * 0.2)

        pen = RegularPolygon(n=5, color=GREEN, stroke_width=6)
        pen.set_fill(GREEN, opacity=0.55).scale(1.05).move_to(RIGHT * 3.0 + UP * 0.2)

        self.play(Create(sq), Create(pen), run_time=0.9)
        # 转 1.125 圈而不是整圈：整圈会让终点朝向和起点重合，看不出"转了多少"
        self.play(
            RotateAndColor(sq, angle=TAU * 1.125, start_color=BLUE, end_color=RED, run_time=2.6),
            RotateAndColor(pen, angle=-TAU * 1.375, start_color=GREEN, end_color=YELLOW, run_time=2.6),
        )
        self.play(FadeIn(foot("become(starting_mobject)：每帧从起点重算，角度与颜色同步")),
                  run_time=0.5)
        self.wait(1.2)
