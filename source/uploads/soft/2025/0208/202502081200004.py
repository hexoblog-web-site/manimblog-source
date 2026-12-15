# -*- coding: utf-8 -*-
"""get_arc_center 不是读属性，是从前两个锚点的法线交点反算。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ArcCenter(Scene):
    def construct(self):
        title = cn("圆心是反算出来的", 26).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        arc = Arc(radius=1.6, angle=PI * 1.2, start_angle=PI / 6,
                  arc_center=LEFT * 1.5, color=BLUE_C, stroke_width=5)
        self.play(Create(arc), run_time=1.3)

        center = arc.get_arc_center()
        dot_c = Dot(center, color=YELLOW, radius=0.1)
        self.play(FadeIn(dot_c), run_time=0.5)
        c0 = cap("get_arc_center()",
                 "取前两个锚点，做法线求交点", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.4)
        self.play(FadeOut(c0), run_time=0.3)

        # 截取前两个锚点对应的手柄，画法线
        a1, h1, h2, a2 = arc.points[:4]
        n1 = rotate_vector(h1 - a1, TAU / 4)
        n2 = rotate_vector(h2 - a2, TAU / 4)
        l1 = Line(a1 - n1 * 1.8, a1 + n1 * 1.8, color=TEAL_C,
                  stroke_width=2).set_opacity(0.7)
        l2 = Line(a2 - n2 * 1.8, a2 + n2 * 1.8, color=ORANGE,
                  stroke_width=2).set_opacity(0.7)
        self.play(Create(l1), Create(l2), run_time=1.0)
        c1 = cap("normal(a1, h1) x normal(a2, h2)",
                 "两条法线交于圆心，整圆也能反算", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.8)
