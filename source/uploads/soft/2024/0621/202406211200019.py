# -*- coding: utf-8 -*-
"""068 支4: Star 的 density —— 只在 inner_radius 未指定时有效；>= n/2 抛 ValueError。"""
from manim import *


class StarDensity(Scene):
    def construct(self):
        kw = dict(font="STLiti")
        title = Text("Star 的 density：原稿说反了生效条件", font_size=34, color=RED, **kw).to_edge(UP, buff=0.35)
        rule = Line(LEFT * 6.8, RIGHT * 6.8, color=BLUE_B, stroke_width=3).next_to(title, DOWN, buff=0.18)
        self.play(FadeIn(title), FadeIn(rule), run_time=0.7)

        items = [
            ("density=1", Star(n=9, density=1).scale(0.9), GREEN),
            ("density=2 默认", Star(n=9, density=2).scale(0.9), YELLOW),
            ("density=4", Star(n=9, density=4).scale(0.9), ORANGE),
        ]
        cells = VGroup()
        for code, shape, color in items:
            shape.set_stroke(color, width=3)
            c = Text(code, font_size=16, color=color, font="Consolas")
            cells.add(VGroup(shape, c).arrange(DOWN, buff=0.2))
        cells.arrange(RIGHT, buff=0.9).shift(UP * 0.15)
        for cell in cells:
            self.play(Create(cell[0]), FadeIn(cell[1]), run_time=0.9)

        note1 = Text("density 只在 inner_radius=None 时生效（源码 if inner_radius is None）",
                     font_size=17, color=TEAL, **kw).to_edge(DOWN, buff=0.65)
        note2 = Text("density >= n/2 抛 ValueError；指定 inner_radius 后 density 被忽略",
                     font_size=16, color=GREY_B, **kw).to_edge(DOWN, buff=0.28)
        self.play(FadeIn(note1), FadeIn(note2), run_time=0.6)
        self.wait(1.8)
