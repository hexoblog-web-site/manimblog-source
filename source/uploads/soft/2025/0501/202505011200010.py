# -*- coding: utf-8 -*-
"""GrowFromEdge 的 edge 取包围盒临界点，四个方向各长一次。"""
from manim import *


class GrowEdgeDirections(Scene):
    def construct(self):
        title = Text("同一个 edge 参数，四个方向", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        sub = Text("GrowFromEdge · get_critical_point(edge)", font="Consolas",
                   font_size=17, color=GREY_B).next_to(title, DOWN, buff=0.12)
        self.add(title, sub)

        squares = VGroup(*[
            Square(side_length=1.1, color=c).move_to(p)
            for c, p in zip([BLUE, RED, GREEN, YELLOW],
                            [LEFT * 3.6 + UP * 1.2, LEFT * 1.2 + UP * 1.2,
                             RIGHT * 1.2 + UP * 1.2, RIGHT * 3.6 + UP * 1.2])
        ])
        dots = VGroup(*[
            Dot(radius=0.08, color=c)
            for c in [BLUE, RED, GREEN, YELLOW]
        ])
        for d, s, e in zip(dots, squares, [DOWN, RIGHT, UP, LEFT]):
            d.move_to(s.get_critical_point(e))
        self.add(squares, dots)

        note = Text("小圆点是各方向 edge 的起点", font="STLiti",
                    font_size=19, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.3)
        for sq, edge in zip(squares, [DOWN, RIGHT, UP, LEFT]):
            self.play(GrowFromEdge(sq, edge, run_time=1.5))
        self.wait(0.4)
