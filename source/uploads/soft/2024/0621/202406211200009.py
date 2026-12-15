# -*- coding: utf-8 -*-
"""068 支1: Triangle 与 Square —— 默认参数、等边验证、side_length。"""
from manim import *


class TriangleSquare(Scene):
    def construct(self):
        kw = dict(font="STLiti")
        title = Text("Triangle 与 Square：最简的两个", font_size=36, color=RED, **kw).to_edge(UP, buff=0.35)
        rule = Line(LEFT * 6.6, RIGHT * 6.6, color=BLUE_B, stroke_width=3).next_to(title, DOWN, buff=0.18)
        self.play(FadeIn(title), FadeIn(rule), run_time=0.7)

        tri = Triangle().scale(1.2).shift(LEFT * 3.6)
        tri.set_stroke(BLUE, width=4)
        t_lbl = Text("Triangle() 等边，无专有参数", font_size=18, color=BLUE, **kw).next_to(tri, DOWN, buff=0.4)
        self.play(Create(tri), FadeIn(t_lbl), run_time=1.0)

        q1 = Square(side_length=0.8).shift(RIGHT * 0.6 + UP * 0.7)
        q2 = Square(side_length=1.6).shift(RIGHT * 2.6 + UP * 0.7)
        q3 = Square(side_length=2.4).shift(RIGHT * 5.2 + UP * 0.7)
        for q in (q1, q2, q3):
            q.set_stroke(GREEN, width=3)
        q_lbl = Text("Square(side_length=0.8/1.6/2.4)", font_size=17, color=GREEN, font="Consolas").shift(RIGHT * 3.0 + DOWN * 0.9)
        self.play(LaggedStart(*[Create(q) for q in (q1, q2, q3)], lag_ratio=0.25), run_time=1.4)
        self.play(FadeIn(q_lbl), run_time=0.5)

        note = Text("Triangle 继承 RegularPolygon；Square 继承 Rectangle（默认 side_length=2）",
                    font_size=17, color=TEAL, **kw).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.8)
