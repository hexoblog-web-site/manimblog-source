# -*- coding: utf-8 -*-
"""070 支4: round_corners 三个真实参数 —— radius / evenly_distribute_anchors / components_per_rounded_corner。"""
from manim import *


class RoundCornersDemo(Scene):
    def construct(self):
        kw = dict(font="STLiti")
        title = Text("round_corners：把尖角磨圆", font_size=38, color=RED, **kw).to_edge(UP, buff=0.35)
        rule = Line(LEFT * 6.6, RIGHT * 6.6, color=BLUE_B, stroke_width=3).next_to(title, DOWN, buff=0.18)
        self.play(FadeIn(title), FadeIn(rule), run_time=0.7)

        sq = Square(side_length=2.2).shift(LEFT * 3.8)
        sq.set_stroke(GREY_B, width=3)
        self.play(Create(sq), run_time=0.8)
        lbl0 = Text("原始：尖角", font_size=18, color=GREY_B, **kw).next_to(sq, DOWN, buff=0.3)
        self.play(FadeIn(lbl0), run_time=0.4)

        r1 = RegularPolygon(4, start_angle=PI / 4).scale(1.55).shift(ORIGIN)
        r1.set_stroke(GREEN, width=3)
        r1.round_corners(radius=0.45)
        self.play(Create(r1), run_time=0.9)
        lbl1 = Text("radius=0.45", font_size=18, color=GREEN, font="Consolas").next_to(r1, DOWN, buff=0.3)
        self.play(FadeIn(lbl1), run_time=0.4)

        r2 = RegularPolygon(4, start_angle=PI / 4).scale(1.55).shift(RIGHT * 3.8)
        r2.set_stroke(ORANGE, width=3)
        r2.round_corners(radius=0.75, evenly_distribute_anchors=True)
        self.play(Create(r2), run_time=0.9)
        lbl2 = Text("radius=0.75 + 均分锚点", font_size=18, color=ORANGE, **kw).next_to(r2, DOWN, buff=0.3)
        self.play(FadeIn(lbl2), run_time=0.4)

        note = Text("负 radius 磨成凹角；components_per_rounded_corner 控制每段点数",
                    font_size=18, color=TEAL, **kw).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(2.0)
