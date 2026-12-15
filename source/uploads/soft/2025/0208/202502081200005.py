# -*- coding: utf-8 -*-
"""ArcBetweenPoints 与 point_from_proportion：按两点造弧、按比例取点。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ArcBetween(Scene):
    def construct(self):
        title = cn("两点定弧，比例取点", 26).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        p1 = LEFT * 3.2 + DOWN * 0.6
        p2 = RIGHT * 3.2 + DOWN * 0.6
        d1 = Dot(p1, color=RED, radius=0.1)
        d2 = Dot(p2, color=GREEN, radius=0.1)
        self.play(FadeIn(d1), FadeIn(d2), run_time=0.5)

        a1 = ArcBetweenPoints(p1, p2, angle=PI * 0.6,
                              color=BLUE_C, stroke_width=5)
        self.play(Create(a1), run_time=1.3)
        c0 = cap("ArcBetweenPoints(p1, p2, angle)",
                 "两点与弯曲角定一条弧", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.3)
        self.play(FadeOut(c0), run_time=0.3)

        a2 = ArcBetweenPoints(p1, p2, angle=-PI * 0.6,
                              color=TEAL_C, stroke_width=5)
        self.play(Transform(a1, a2), run_time=1.2)
        c1 = cap("angle < 0",
                 "同两点，正负角给出上下两条弧", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.3)
        self.play(FadeOut(c1), run_time=0.3)

        marks = VGroup()
        for t, col in [(0.25, YELLOW), (0.5, ORANGE), (0.75, RED)]:
            marks.add(Dot(a1.point_from_proportion(t), color=col, radius=0.1))
        self.play(FadeIn(marks), run_time=0.6)
        c2 = cap("point_from_proportion(t)",
                 "t 从 0 到 1，按曲线长度比例取点", ORANGE)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(1.6)
