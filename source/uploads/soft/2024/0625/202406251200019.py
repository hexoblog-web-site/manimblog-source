# -*- coding: utf-8 -*-
"""069 支4: 原稿没提的两个坑 —— 共线三点 ValueError、Annulus 传 radius 被覆盖。"""
from manim import *


class CirclePitfalls(Scene):
    def construct(self):
        kw = dict(font="STLiti")
        title = Text("两个容易踩的坑", font_size=38, color=RED, **kw).to_edge(UP, buff=0.35)
        rule = Line(LEFT * 6.6, RIGHT * 6.6, color=BLUE_B, stroke_width=3).next_to(title, DOWN, buff=0.18)
        self.play(FadeIn(title), FadeIn(rule), run_time=0.7)

        # 坑1：共线三点
        h1 = Text("1. from_three_points 共线三点 -> ValueError", font_size=21, color=YELLOW, **kw)
        h1.shift(UP * 1.85 + LEFT * 2.7)
        code1 = Text("ValueError: The lines are parallel", font_size=16, color=RED, font="Consolas")
        code1.next_to(h1, DOWN, buff=0.25, aligned_edge=LEFT)
        pts_line = Line(LEFT * 1.2, RIGHT * 1.2, color=GREY_B, stroke_width=2)
        pts_line.shift(LEFT * 3.4 + DOWN * 0.95)
        dots = VGroup(*[Dot(p, color=RED) for p in
                        [LEFT * 4.6 + DOWN * 0.95, LEFT * 3.4 + DOWN * 0.95, LEFT * 2.2 + DOWN * 0.95]])
        self.play(FadeIn(h1), FadeIn(code1), FadeIn(pts_line), FadeIn(dots), run_time=0.9)

        # 坑2：Annulus radius 被覆盖
        h2 = Text("2. Annulus(radius=3) 被静默覆盖", font_size=21, color=YELLOW, **kw)
        h2.shift(UP * 1.85 + RIGHT * 3.1)
        code2 = VGroup(
            Text("outer_radius = 2", font_size=16, color=RED, font="Consolas"),
            Text("（radius=3 被无视）", font_size=16, color=RED, **kw),
        ).arrange(RIGHT, buff=0.18)
        code2.next_to(h2, DOWN, buff=0.25, aligned_edge=LEFT)
        ring = Annulus(inner_radius=0.6, outer_radius=1.0, color=ORANGE)
        ring.shift(RIGHT * 3.2 + DOWN * 0.85)
        self.play(FadeIn(h2), FadeIn(code2), FadeIn(ring), run_time=0.9)

        note = Text("generate_points 用 inner/outer_radius 重算点，radius 参数被无视",
                    font_size=18, color=TEAL, **kw).to_edge(DOWN, buff=0.28)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(2.2)
