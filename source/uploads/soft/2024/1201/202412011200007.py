# -*- coding: utf-8 -*-
import math
"""106-2 density 阶梯：固定 n=9，density 取 1/2/3/4 对照。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


def ct(s, size=24, color=WHITE):
    return Text(s, font=CN, font_size=size, color=color)


def mt(s, size=20, color=WHITE):
    return Text(s, font=MONO, font_size=size, color=color)


class DensityLadder(Scene):
    def construct(self):
        title = ct("固定 n=9：density 决定连接方式", 32, WHITE)
        title.to_edge(UP, buff=0.42)
        sub = mt("RegularPolygram(9, density=d)", 19, GREY_B)
        sub.next_to(title, DOWN, buff=0.16)

        specs = [
            (1, BLUE, "正九边形", "{9/1}"),
            (2, GREEN_B, "九角星", "{9/2}"),
            (3, ORANGE, "三个三角形", "3{3/1}"),
            (4, RED, "密九角星", "{9/4}"),
        ]
        shapes = VGroup()
        labels = VGroup()
        for i, (d, color, name, sym) in enumerate(specs):
            x = -4.9 + i * 3.27
            poly = RegularPolygram(
                9, density=d, radius=1.30, color=color,
                fill_color=color, fill_opacity=0.18, stroke_width=5
            )
            poly.move_to([x, 0.65, 0])
            tag = mt("d=%d" % d, 23, color)
            tag.move_to([x, -1.42, 0])
            cap = ct(name, 19, WHITE)
            cap.move_to([x, -1.92, 0])
            symt = mt(sym, 17, GREY_B)
            symt.move_to([x, -2.34, 0])
            shapes.add(poly)
            labels.add(tag, cap, symt)

        note = ct("连通分支数 = gcd(n, d)：d=3 时 gcd=3，裂成三个三角形", 20, YELLOW)
        note.move_to([0, -3.15, 0])

        self.play(FadeIn(title), FadeIn(sub), run_time=0.6)
        for poly in shapes:
            self.play(Create(poly), run_time=0.75)
        self.play(FadeIn(labels), FadeIn(note), run_time=0.7)
        self.wait(1.0)
