# -*- coding: utf-8 -*-
import math
"""106-3 不互质退化：n=8，density=1/2/3/4，用 get_vertex_groups 实测分支数。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


def ct(s, size=24, color=WHITE):
    return Text(s, font=CN, font_size=size, color=color)


def mt(s, size=20, color=WHITE):
    return Text(s, font=MONO, font_size=size, color=color)


class CoprimeTrap(Scene):
    def construct(self):
        title = ct("n=8：density 不互质时图形会分裂", 31, WHITE)
        title.to_edge(UP, buff=0.42)
        sub = mt("groups = gcd(n, d)", 19, GREY_B)
        sub.next_to(title, DOWN, buff=0.16)

        specs = [
            (1, BLUE, "正八边形"),
            (2, YELLOW, "两个正方形"),
            (3, GREEN_B, "八角星 {8/3}"),
            (4, RED, "四条直径"),
        ]
        shapes = VGroup()
        labels = VGroup()
        for i, (d, color, name) in enumerate(specs):
            x = -4.9 + i * 3.27
            poly = RegularPolygram(
                8, density=d, radius=1.30, color=color,
                fill_color=color, fill_opacity=0.18, stroke_width=5
            )
            poly.move_to([x, 0.70, 0])
            tag = mt("d=%d" % d, 23, color)
            tag.move_to([x, -1.40, 0])
            cap = ct(name, 18, WHITE)
            cap.move_to([x, -1.90, 0])
            gt = mt("groups=%d" % len(poly.get_vertex_groups()), 15, GREY_B)
            gt.move_to([x, -2.36, 0])
            shapes.add(poly)
            labels.add(tag, cap, gt)

        note = ct("注意：d=2 是两个正方形，d=3 才是单一八角星", 20, YELLOW)
        note.move_to([0, -3.18, 0])

        self.play(FadeIn(title), FadeIn(sub), run_time=0.6)
        for poly in shapes:
            self.play(Create(poly), run_time=0.75)
        self.play(FadeIn(labels), FadeIn(note), run_time=0.7)
        self.wait(1.0)
