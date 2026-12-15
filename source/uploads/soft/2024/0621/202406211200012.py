# -*- coding: utf-8 -*-
"""068 支2: Rectangle 的 grid_xstep/grid_ystep —— 画网格线，不是切 submobjects。"""
from manim import *


class RectangleGrid(Scene):
    def construct(self):
        kw = dict(font="STLiti")
        title = Text("Rectangle 分块：grid_xstep 是网格线间距", font_size=34, color=RED, **kw).to_edge(UP, buff=0.35)
        rule = Line(LEFT * 6.8, RIGHT * 6.8, color=BLUE_B, stroke_width=3).next_to(title, DOWN, buff=0.18)
        self.play(FadeIn(title), FadeIn(rule), run_time=0.7)

        r1 = Rectangle(width=4, height=2, grid_xstep=1, grid_ystep=1, color=BLUE).shift(UP * 1.5)
        r1.set_stroke(BLUE, width=3)
        r1.grid_lines.set_stroke(BLUE, width=2)
        self.add(r1)
        self.play(Create(r1.grid_lines), run_time=1.2)
        lbl1 = Text("grid_xstep=1, grid_ystep=1：间距 1 的网格", font_size=17, color=BLUE, **kw).next_to(r1, DOWN, buff=0.18)
        self.play(FadeIn(lbl1), run_time=0.5)

        r2 = Rectangle(width=4, height=2, grid_xstep=0.5, grid_ystep=0.5, color=ORANGE).shift(DOWN * 1.5)
        r2.set_stroke(ORANGE, width=3)
        r2.grid_lines.set_stroke(ORANGE, width=2)
        self.add(r2)
        self.play(Create(r2.grid_lines), run_time=1.2)
        lbl2 = Text("grid_xstep=0.5：网格更密", font_size=17, color=ORANGE, **kw).next_to(r2, DOWN, buff=0.18)
        self.play(FadeIn(lbl2), run_time=0.5)

        note = Text("网格线在 grid_lines 属性里；submobjects 仍是 0，不是切成小块",
                    font_size=17, color=TEAL, **kw).to_edge(DOWN, buff=0.18)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.8)
