# -*- coding: utf-8 -*-
import math
"""106-4 从 RegularPolygon 到 RegularPolygram：density=1 与 density=2 的变换。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


def ct(s, size=24, color=WHITE):
    return Text(s, font=CN, font_size=size, color=color)


def mt(s, size=20, color=WHITE):
    return Text(s, font=MONO, font_size=size, color=color)


class PolygonToPolygram(Scene):
    def construct(self):
        title = ct("从正多边形到星形", 33, WHITE)
        title.to_edge(UP, buff=0.42)

        left = RegularPolygon(
            5, radius=1.95, color=BLUE,
            fill_color=BLUE, fill_opacity=0.22, stroke_width=5
        )
        left.move_to([-3.0, 0.55, 0])
        right = RegularPolygram(
            5, density=2, radius=1.95, color=GOLD,
            fill_color=GOLD, fill_opacity=0.28, stroke_width=5
        )
        right.move_to([3.0, 0.55, 0])

        arrow = Arrow([-1.15, 0.55, 0], [1.15, 0.55, 0],
                      buff=0, color=GREY_B, stroke_width=4)
        amark = mt("density 1 -> 2", 17, GREY_B)
        amark.next_to(arrow, UP, buff=0.25)

        ltag = mt("RegularPolygon(5)", 19, BLUE)
        ltag.move_to([-3.0, -1.95, 0])
        lcap = ct("等价于 density=1", 19, WHITE)
        lcap.move_to([-3.0, -2.42, 0])

        rtag = mt("RegularPolygram(5, density=2)", 18, GOLD)
        rtag.move_to([3.0, -1.95, 0])
        rcap = ct("五角星 {5/2}", 19, WHITE)
        rcap.move_to([3.0, -2.42, 0])

        note = ct("RegularPolygon 继承自 RegularPolygram，只是把 density 固定为 1", 19, GREY_A)
        note.move_to([0, -3.24, 0])

        self.play(FadeIn(title), run_time=0.55)
        self.play(FadeIn(left), FadeIn(ltag), FadeIn(lcap), run_time=0.7)
        self.play(FadeIn(arrow), FadeIn(amark), run_time=0.5)
        self.play(TransformFromCopy(left, right), run_time=1.8)
        self.play(FadeIn(rtag), FadeIn(rcap), FadeIn(note), run_time=0.7)
        self.wait(1.0)
