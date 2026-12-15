# -*- coding: utf-8 -*-
"""旋转中心决定轨迹形状：绕自身、绕定点、绕原点。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class PivotShapes(Scene):
    def construct(self):
        title = cn("同一个点，三种旋转中心", 26).to_edge(UP, buff=0.26)
        specs = [
            ("about_point=RIGHT*2", "绕定点转，走出一段圆弧",
             RIGHT * 1.4, ORANGE, LEFT * 3.2),
            ("about_point=ORIGIN", "绕原点转，轨迹是整圆",
             ORIGIN, TEAL, RIGHT * 3.4),
        ]
        group = VGroup()
        for code, note, pivot, col, off in specs:
            pivot_dot = Dot(pivot + off, color=GREY_B, radius=0.06)
            dot = Dot(off + LEFT * 0.9, color=YELLOW, radius=0.09)
            trace = TracedPath(dot.get_center, stroke_color=col, stroke_width=3)
            lab = VGroup(mono(code, 15, col), cn(note, 14, col)).arrange(
                DOWN, buff=0.04).move_to(off + DOWN * 2.6)
            group.add(VGroup(pivot_dot, dot, trace, lab))
        self.add(*[obj for g in group for obj in g])
        self.play(FadeIn(title), run_time=0.6)

        self.play(Rotating(group[0][1], angle=PI, about_point=group[0][0].get_center(),
                           run_time=2.6, rate_func=linear),
                  Rotating(group[1][1], angle=TAU, about_point=group[1][0].get_center(),
                           run_time=2.6, rate_func=linear))
        self.wait(0.5)
        c0 = cap("Rotating(dot, angle, about_point=p)",
                 "轨迹跟着旋转中心走，中心换形状就换", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c0), FadeOut(title), run_time=0.5)
