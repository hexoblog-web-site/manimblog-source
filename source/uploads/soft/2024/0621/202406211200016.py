# -*- coding: utf-8 -*-
"""068 支3: RoundedRectangle 的 corner_radius —— 1/2/4 个值，3 个报错。"""
from manim import *


class CornerRadius(Scene):
    def construct(self):
        kw = dict(font="STLiti")
        title = Text("RoundedRectangle 的 corner_radius", font_size=36, color=RED, **kw).to_edge(UP, buff=0.35)
        rule = Line(LEFT * 6.6, RIGHT * 6.6, color=BLUE_B, stroke_width=3).next_to(title, DOWN, buff=0.18)
        self.play(FadeIn(title), FadeIn(rule), run_time=0.7)

        items = [
            ("0.4", RoundedRectangle(corner_radius=0.4, width=2.2, height=1.5), "四角同值", BLUE),
            ("[0.2, 0.6]", RoundedRectangle(corner_radius=[0.2, 0.6], width=2.2, height=1.5), "两组对角", GREEN),
            ("[0.1,0.6,0.3,0.9]", RoundedRectangle(corner_radius=[0.1, 0.6, 0.3, 0.9], width=2.2, height=1.5), "四角各一", ORANGE),
        ]
        cells = VGroup()
        for code, shape, desc, color in items:
            shape.set_stroke(color, width=3)
            c = Text(code, font_size=15, color=color, font="Consolas")
            d = Text(desc, font_size=14, color=GREY_B, **kw)
            cells.add(VGroup(shape, c, d).arrange(DOWN, buff=0.14))
        cells.arrange(RIGHT, buff=0.5).shift(DOWN * 0.3).scale(0.92)
        for cell in cells:
            self.play(FadeIn(cell), run_time=0.7)

        note = Text("列表长度 1/2/4 合法；传 3 个值报 ValueError（zip 长度不匹配）",
                    font_size=17, color=TEAL, **kw).to_edge(DOWN, buff=0.22)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.8)
