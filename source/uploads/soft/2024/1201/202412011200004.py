# -*- coding: utf-8 -*-
import math
"""106-1 星形墙：n=5/7/9 固定 density=2，演示 n 决定星形角数。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


def ct(s, size=24, color=WHITE):
    return Text(s, font=CN, font_size=size, color=color)


def mt(s, size=20, color=WHITE):
    return Text(s, font=MONO, font_size=size, color=color)


class StarWall(Scene):
    def construct(self):
        title = ct("星形墙：n 决定角数", 34, WHITE)
        title.to_edge(UP, buff=0.42)
        sub = mt("RegularPolygram(n, density=2)", 19, GREY_B)
        sub.next_to(title, DOWN, buff=0.16)

        specs = [
            (5, 1.50, YELLOW, "五角星"),
            (7, 1.62, PINK, "七角星"),
            (9, 1.72, BLUE, "九角星"),
        ]
        shapes = VGroup()
        labels = VGroup()
        for i, (n, radius, color, name) in enumerate(specs):
            x = -4.6 + i * 4.6
            star = RegularPolygram(
                n, density=2, radius=radius, color=color,
                fill_color=color, fill_opacity=0.22, stroke_width=5
            )
            star.move_to([x, 0.55, 0])
            tag = mt("n=%d  d=2" % n, 22, color)
            tag.move_to([x, -1.62, 0])
            cap = ct(name, 23, WHITE)
            cap.move_to([x, -2.14, 0])
            shapes.add(star)
            labels.add(tag, cap)

        note = ct("同一 density=2，n 越大角越多、边越密", 21, GREY_A)
        note.move_to([0, -3.18, 0])

        self.play(FadeIn(title), FadeIn(sub), run_time=0.6)
        for star in shapes:
            self.play(Create(star), run_time=0.85)
        self.play(FadeIn(labels), FadeIn(note), run_time=0.7)
        self.wait(1.0)
