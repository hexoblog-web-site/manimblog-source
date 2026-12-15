# -*- coding: utf-8 -*-
"""GrowArrow 从箭头起点长到尖端；不是沿路径，是 scale(0, scale_tips=True)。"""
from manim import *


class GrowArrowTail(Scene):
    def construct(self):
        title = Text("箭头从尾部长到尖端", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        sub = Text("GrowArrow · scale(0, scale_tips=True)", font="Consolas",
                   font_size=17, color=GREY_B).next_to(title, DOWN, buff=0.12)
        self.add(title, sub)

        arrows = VGroup(
            Arrow(LEFT * 4 + UP * 1.2, LEFT * 0.6 + UP * 1.2,
                  color=BLUE, stroke_width=7),
            Arrow(RIGHT * 0.6 + DOWN * 0.2, RIGHT * 4 + DOWN * 0.2,
                  color=RED, stroke_width=7),
        )
        self.add(arrows)
        marks = VGroup(*[
            Dot(a.get_start(), radius=0.09, color=YELLOW) for a in arrows
        ])
        self.add(marks)

        note = Text("黄点是箭头起点，point_color 给起始色", font="STLiti",
                    font_size=18, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.3)
        self.play(GrowArrow(arrows[0], point_color=GREEN, run_time=2.6),
                  GrowArrow(arrows[1], point_color=YELLOW, run_time=2.6))
        self.wait(0.5)
