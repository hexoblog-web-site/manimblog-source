# -*- coding: utf-8 -*-
# 174 例二：about_point 决定绕哪里转
# 渲染：manim -qh -r 1920,1080 --fps 60 <本文件> AboutPointCompare

from manim import *
import numpy as np


def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=18, color=YELLOW).next_to(t, DOWN, buff=0.12)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font="STLiti", font_size=21, color=YELLOW).to_edge(DOWN, buff=0.42)


class RotateAndColor(Animation):
    """旋转的同时做颜色插值。"""

    def __init__(self, mobject, angle=TAU, start_color=BLUE,
                 end_color=RED, about_point=None, **kwargs):
        self.angle = angle
        self.start_color = start_color
        self.end_color = end_color
        self.about_point = about_point
        super().__init__(mobject, **kwargs)

    def interpolate_mobject(self, alpha):
        self.mobject.become(self.starting_mobject)
        center = self.about_point
        if center is None:
            center = self.starting_mobject.get_center()
        self.mobject.rotate(alpha * self.angle, about_point=center)
        col = interpolate_color(self.start_color, self.end_color, alpha)
        self.mobject.set_color(col)


class AboutPointCompare(Scene):
    def construct(self):
        self.add(head("about_point：原地自转，还是绕原点公转",
                      "about_point=None  vs  about_point=ORIGIN"))

        left_pos = LEFT * 3.3 + DOWN * 0.15
        right_pos = RIGHT * 1.9 + DOWN * 0.15
        radius = float(np.linalg.norm(right_pos))

        left = Square(side_length=1.3, color=TEAL).set_fill(TEAL, opacity=0.55)
        left.move_to(left_pos)
        right = Square(side_length=1.3, color=ORANGE).set_fill(ORANGE, opacity=0.55)
        right.move_to(right_pos)

        track = DashedVMobject(
            Circle(radius=radius, color=GREY_B, stroke_width=2), num_dashes=64
        )

        dot_l = Dot(left_pos, radius=0.06, color=TEAL)
        dot_o = Dot(ORIGIN, radius=0.09, color=ORANGE)
        tag_o = Text("O", font="Consolas", font_size=22, color=ORANGE)
        tag_o.next_to(dot_o, DL, buff=0.10)

        self.play(FadeIn(track), run_time=0.7)
        self.play(Create(left), Create(right), FadeIn(dot_l), FadeIn(dot_o), FadeIn(tag_o),
                  run_time=0.9)

        self.play(
            # 左：不传 about_point，绕自身中心转，位置一动不动
            RotateAndColor(left, angle=TAU * 1.125, start_color=TEAL, end_color=BLUE,
                           run_time=3.0),
            # 右：传 about_point=ORIGIN，整块图形绕原点转，位置沿虚线圆移动
            RotateAndColor(right, angle=TAU, start_color=ORANGE, end_color=RED,
                           about_point=ORIGIN, run_time=3.0),
        )
        self.play(FadeIn(foot("同一个类，只换 about_point：青块原地自转，橙块绕 O 公转")),
                  run_time=0.5)
        self.wait(1.2)
