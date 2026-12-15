# -*- coding: utf-8 -*-
"""Angle 的顶点、半径与标签位置。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class FixedAngle(Scene):
    def construct(self):
        title = cn("两条线一交，弧就有了依据", 26).to_edge(UP, buff=0.26)
        o = LEFT * 3.6 + DOWN * 2.2
        l1 = Line(o, o + RIGHT * 7.4, color=BLUE_B, stroke_width=4)
        l2 = Line(o, o + UP * 4.0 + RIGHT * 4.2, color=TEAL, stroke_width=4)
        self.play(FadeIn(title), Create(l1), Create(l2), run_time=1.6)

        arc = Angle(l1, l2, radius=1.3, color=YELLOW, stroke_width=4)
        lab = Text("θ", font_size=44, color=YELLOW)
        lab.move_to(arc.point_from_proportion(0.5)
                    + (arc.point_from_proportion(0.5) - o) * 0.35)
        self.play(Create(arc), FadeIn(lab), run_time=1.4)

        c1 = cap("Angle(l1, l2, radius=1.0)", "顶点是两线交点，半径 1.0 决定弧多大")
        self.play(FadeIn(c1), run_time=0.4)
        self.wait(1.2)

        arc2 = Angle(l1, l2, radius=2.5, color=ORANGE, stroke_width=4)
        c2 = cap("radius=2.0", "同一个角，弧向后让开，标签也跟着外移")
        self.play(FadeOut(c1), FadeOut(arc), FadeOut(lab), run_time=0.3)
        self.play(Create(arc2), FadeIn(c2), run_time=1.2)
        lab2 = Text("θ", font_size=44, color=ORANGE)
        lab2.move_to(arc2.point_from_proportion(0.5)
                     + (arc2.point_from_proportion(0.5) - o) * 0.3)
        self.play(FadeIn(lab2), run_time=0.4)
        self.wait(1.4)

        c3 = cap("get_value(degrees=True)", "它同时记住了角度值，单位可选度或弧度")
        self.play(FadeOut(c2), FadeIn(c3), run_time=0.4)
        val = mono("%.1f°" % arc2.get_value(degrees=True), 30, ORANGE)
        val.move_to(o + RIGHT * 5.4 + UP * 2.5)
        self.play(FadeIn(val), run_time=0.5)
        self.wait(1.6)
