# -*- coding: utf-8 -*-
"""042 场景0：通用圆弧 Arc 的 radius / start_angle / angle / arc_center。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class ArcBasics(Scene):
    """四个参数：半径定大小，start_angle+angle 定起终点，arc_center 定圆心。"""

    def construct(self):
        title = VGroup(
            Text("通用圆弧 Arc：", font=CN, font_size=30, color=BLUE_B),
            Text("radius / start_angle / angle / arc_center", font=MONO,
                 font_size=18, color=YELLOW),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.32)
        sub = Text("正角逆时针；起点 = start_angle，终点 = start_angle + angle",
                   font=CN, font_size=17, color=GREY_A).next_to(title, DOWN, buff=0.18)
        self.play(FadeIn(title, shift=DOWN * 0.15), FadeIn(sub), run_time=0.7)

        def cell(label, arc):
            lbl = Text(label, font=MONO, font_size=15, color=YELLOW)
            inner = VGroup(arc, Dot(arc.get_arc_center(), radius=0.055,
                                    color=WHITE))
            return VGroup(lbl, inner).arrange(DOWN, buff=0.18)

        head1 = Text("① radius 决定弧的大小", font=CN, font_size=19,
                     color=TEAL).move_to(UP * 2.15)
        row1 = VGroup(
            cell("radius=0.6", Arc(radius=0.6, angle=PI, color=BLUE_B)),
            cell("radius=1.0", Arc(radius=1.0, angle=PI, color=TEAL)),
            cell("radius=1.4", Arc(radius=1.4, angle=PI, color=GREEN_B)),
        ).arrange(RIGHT, buff=1.0).move_to(UP * 0.95)
        head2 = Text("② start_angle 决定弧的起点", font=CN, font_size=19,
                     color=PURPLE_B).move_to(DOWN * 0.05)
        row2 = VGroup(
            cell("start=0", Arc(radius=0.85, start_angle=0,
                                angle=PI / 2, color=PURPLE_B)),
            cell("start=PI/2", Arc(radius=0.85, start_angle=PI / 2,
                                   angle=PI / 2, color=RED_B)),
            cell("start=PI", Arc(radius=0.85, start_angle=PI,
                                 angle=PI / 2, color=ORANGE)),
        ).arrange(RIGHT, buff=1.0).move_to(DOWN * 1.3)
        self.play(FadeIn(head1), FadeIn(head2), run_time=0.5)
        self.play(LaggedStart(*[Create(c[1][0]) for c in row1], lag_ratio=0.2),
                  run_time=1.3)
        self.play(FadeIn(*[c[0] for c in row1]),
                  FadeIn(*[c[1][1] for c in row1]), run_time=0.4)
        self.play(LaggedStart(*[Create(c[1][0]) for c in row2], lag_ratio=0.2),
                  run_time=1.3)
        self.play(FadeIn(*[c[0] for c in row2]),
                  FadeIn(*[c[1][1] for c in row2]), run_time=0.4)

        note1 = VGroup(
            Text("第三句：angle 是弧长（弧度）；", font=CN, font_size=16, color=GREY_A),
            Text("angle=PI", font=MONO, font_size=15, color=YELLOW),
            Text(" 正好是半圆，", font=CN, font_size=16, color=GREY_A),
            Text("angle=2*PI", font=MONO, font_size=15, color=YELLOW),
            Text(" 是整圆。", font=CN, font_size=16, color=GREY_A),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 2.75)
        note2 = VGroup(
            Text("第四句：arc_center 是圆心，", font=CN, font_size=16, color=GREY_A),
            Text("move_arc_center_to()", font=MONO, font_size=15, color=TEAL),
            Text(" 可整体平移弧。", font=CN, font_size=16, color=GREY_A),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 3.2)
        self.play(FadeIn(note1), FadeIn(note2), run_time=0.6)
        self.wait(2.2)
