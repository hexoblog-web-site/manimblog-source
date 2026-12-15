# -*- coding: utf-8 -*-
"""CubicBezier 吃四个点：首尾是锚点落在曲线上，中间两个是控制点。"""
import numpy as np
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class BezierPoints(Scene):
    def construct(self):
        title = cn("CubicBezier：四个点，只有两个在曲线上", 26)
        self.play(FadeIn(title.to_edge(UP, buff=0.26)), run_time=0.5)
        A = np.array([-3.0, -1.0, 0.0])
        H1 = np.array([-1.7, 2.0, 0.0])
        H2 = np.array([1.8, 1.4, 0.0])
        B = np.array([3.0, -0.8, 0.0])
        frame = VGroup(
            Line(A, H1, stroke_width=2, stroke_color=GREY_B),
            Line(H1, H2, stroke_width=2, stroke_color=GREY_B),
            Line(H2, B, stroke_width=2, stroke_color=GREY_B),
        )
        ctrl = VGroup(Dot(H1, color=YELLOW, radius=0.075),
                      Dot(H2, color=YELLOW, radius=0.075))
        anchors = VGroup(Dot(A, color=WHITE, radius=0.085),
                         Dot(B, color=WHITE, radius=0.085))
        names = VGroup(
            mono("A", 18, WHITE).next_to(A, DOWN, buff=0.14),
            mono("H1", 18).next_to(H1, UP, buff=0.12),
            mono("H2", 18).next_to(H2, UP, buff=0.12),
            mono("B", 18, WHITE).next_to(B, DOWN, buff=0.14),
        )
        self.play(Create(frame), run_time=0.9)
        self.play(FadeIn(ctrl, anchors, names), run_time=0.7)
        curve = CubicBezier(A, H1, H2, B, color=BLUE_C, stroke_width=5)
        self.play(Create(curve), run_time=1.4)
        c0 = cap("CubicBezier(A, H1, H2, B)", "四个点定下一条三次贝塞尔曲线")
        self.play(FadeIn(c0), run_time=0.4)
        self.wait(2.0)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("len(curve.points) == 4",
                 "H1、H2 只是控制点，用来拽弯曲线", TEAL_C)
        self.play(FadeIn(c1), run_time=0.4)
        self.wait(1.9)
        self.play(FadeOut(c1), run_time=0.3)
        c2 = cap("point_lies_on_bezier(H1, points)",
                 "返回 False：曲线不经过控制点，只穿过 A 和 B")
        self.play(FadeIn(c2), run_time=0.4)
        self.wait(2.2)
