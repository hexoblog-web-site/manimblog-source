# -*- coding: utf-8 -*-
"""068 支0: 五个常用多边形的家族与继承关系。"""
from manim import *


class CommonPolygons(Scene):
    def construct(self):
        kw = dict(font="STLiti")
        title = Text("五个常用多边形与它们的父类", font_size=36, color=RED, **kw).to_edge(UP, buff=0.35)
        rule = Line(LEFT * 6.8, RIGHT * 6.8, color=BLUE_B, stroke_width=3).next_to(title, DOWN, buff=0.18)
        self.play(FadeIn(title), FadeIn(rule), run_time=0.7)

        shapes = [
            ("Triangle", Triangle().scale(0.7), "继承 RegularPolygon", BLUE),
            ("Square", Square().scale(0.7), "继承 Rectangle", GREEN),
            ("Rectangle", Rectangle(width=1.8, height=1.0), "继承 Polygon", YELLOW),
            ("RoundedRectangle", RoundedRectangle(corner_radius=0.25, width=1.7, height=1.0), "继承 Rectangle", ORANGE),
            ("Star", Star(n=5).scale(0.7), "继承 Polygon", TEAL),
        ]
        cells = VGroup()
        for name, shape, parent, color in shapes:
            shape.set_stroke(color, width=3)
            lbl = Text(name, font_size=15, color=color, font="Consolas")
            p = Text(parent, font_size=13, color=GREY_B, **kw)
            cell = VGroup(shape, lbl, p).arrange(DOWN, buff=0.14)
            cells.add(cell)
        cells.arrange(RIGHT, buff=0.42).shift(DOWN * 0.35).scale(0.92)
        for cell in cells:
            self.play(FadeIn(cell, shift=UP * 0.2), run_time=0.6)
        self.wait(0.4)

        note = Text("前四个都是 Polygon 家族；Star 继承 Polygon，Triangle 走 RegularPolygon 分支",
                    font_size=17, color=TEAL, **kw).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.8)
