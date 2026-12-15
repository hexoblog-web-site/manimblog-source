# -*- coding: utf-8 -*-
"""070 支2: RegularPolygram 的 density —— 跳跃几个顶点连线，1 就是正多边形。"""
from manim import *


class DensityDemo(Scene):
    def construct(self):
        kw = dict(font="STLiti")
        title = Text("RegularPolygram 的 density：隔几个点连一次", font_size=34, color=RED, **kw).to_edge(UP, buff=0.35)
        rule = Line(LEFT * 6.8, RIGHT * 6.8, color=BLUE_B, stroke_width=3).next_to(title, DOWN, buff=0.18)
        self.play(FadeIn(title), FadeIn(rule), run_time=0.7)

        items = [
            ("density=1", GREEN, "逐个连 = 正多边形", RegularPolygram(9, density=1)),
            ("density=2", YELLOW, "默认，跳 1 个点", RegularPolygram(9, density=2)),
            ("density=3", ORANGE, "跳 2 个点", RegularPolygram(9, density=3)),
        ]
        group = VGroup()
        for label, color, desc, shape in items:
            shape.set_stroke(color, width=3).scale(0.92)
            lbl = Text(label, font_size=20, color=color, font="Consolas")
            d = Text(desc, font_size=17, color=GREY_B, **kw)
            cell = VGroup(shape, lbl, d).arrange(DOWN, buff=0.16)
            group.add(cell)
        group.arrange(RIGHT, buff=0.65).shift(DOWN * 0.35)
        for cell in group:
            self.play(FadeIn(cell, shift=UP * 0.2), run_time=0.7)
        self.wait(0.5)

        note = Text("density=1 时和 RegularPolygon(9) 完全一样", font_size=21, color=TEAL, **kw).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(2.0)
