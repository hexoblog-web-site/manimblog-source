# -*- coding: utf-8 -*-
"""Rotate 继承 Transform：angle 被设成 path_arc，点走圆弧而非直线。"""
from manim import *
import numpy as np


class RotateArc(Scene):
    def construct(self):
        title = Text("Rotate：点沿圆弧走过去", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        sub = Text("Rotate = Transform + path_arc=angle", font="Consolas",
                   font_size=18, color=GREY_B).next_to(title, DOWN,
                                                       buff=0.12)
        dot = Dot(color=BLUE, radius=0.22).move_to(RIGHT * 2.4)
        target = Dot(color=GREEN, radius=0.22).move_to(UP * 2.4)
        # 画出圆弧轨迹
        arc = Arc(radius=2.4, start_angle=0, angle=PI / 2,
                  color=YELLOW, stroke_width=2)
        self.add(title, sub, dot, target, arc)

        note = Text("虚线是点实际走过的弧线", font="STLiti",
                    font_size=19, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.4)
        self.play(Rotate(dot, angle=PI / 2, about_point=ORIGIN,
                         rate_func=linear), run_time=2.6)
        self.wait(0.5)
