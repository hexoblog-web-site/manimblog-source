# -*- coding: utf-8 -*-
import math
"""107-3 四种几何体：Rectangle / Square / RoundedRectangle / Polygon 都能 get_corner。"""
from manim import *


class ShapeCorners(Scene):
    def construct(self):
        title = Text("四类几何体都能 get_corner", font="STLiti",
                     font_size=31, color=WHITE).to_edge(UP, buff=0.42)

        shapes = VGroup(
            Rectangle(width=3.2, height=2.0, color=BLUE),
            Square(side_length=2.0, color=TEAL),
            RoundedRectangle(width=3.2, height=2.0, corner_radius=0.4,
                             color=ORANGE),
            RegularPolygon(n=6, radius=1.2, color=RED),
        ).arrange(RIGHT, buff=0.75).shift(DOWN * 0.2)

        names = ["Rectangle", "Square", "RoundedRect", "Polygon"]
        groups = VGroup()
        for shape, name in zip(shapes, names):
            dot = Dot(shape.get_corner(UP + RIGHT), color=YELLOW, radius=0.09)
            lab = Text(name, font="Consolas", font_size=15, color=GREY_B
                       ).next_to(shape, DOWN, buff=0.3)
            groups.add(VGroup(shape, dot, lab))

        note = Text("黄点：get_corner(UP+RIGHT) 的位置",
                    font="STLiti", font_size=19, color=YELLOW
                    ).to_edge(DOWN, buff=0.45)

        self.play(FadeIn(title), run_time=0.5)
        for g in groups:
            self.play(Create(g[0]), run_time=0.7)
        self.play(FadeIn(*[g[1] for g in groups]), run_time=0.6)
        self.play(FadeIn(*[g[2] for g in groups], note), run_time=0.6)
        self.wait(1.4)
