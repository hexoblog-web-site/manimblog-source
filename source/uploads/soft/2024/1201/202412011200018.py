# -*- coding: utf-8 -*-
import math
"""106-5 Star 独立实现与 round_corners 圆角星形（CE 0.22.1 无 RoundPolygram）。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


def ct(s, size=24, color=WHITE):
    return Text(s, font=CN, font_size=size, color=color)


def mt(s, size=20, color=WHITE):
    return Text(s, font=MONO, font_size=size, color=color)


class RoundedStar(Scene):
    def construct(self):
        title = ct("Star 类与圆角星形", 32, WHITE)
        title.to_edge(UP, buff=0.40)

        # 上排：Star 是独立实现，外顶点 + 内顶点交替，没有交叉线
        star = Star(5, outer_radius=1.35, color=RED,
                    fill_color=RED, fill_opacity=0.22, stroke_width=5)
        star.move_to([-2.9, 1.05, 0])
        poly = RegularPolygram(
            5, density=2, radius=1.35, color=BLUE,
            fill_color=BLUE, fill_opacity=0.18, stroke_width=5
        )
        poly.move_to([2.9, 1.05, 0])
        stag = mt("Star(5)", 20, RED)
        stag.move_to([-2.9, -0.48, 0])
        ptag = mt("RegularPolygram(5, d=2)", 18, BLUE)
        ptag.move_to([2.9, -0.48, 0])
        cmpnote = ct("Star 外内顶点交替不交叉；Polygram  stepping 连线会交叉", 17, GREY_A)
        cmpnote.move_to([0, -0.95, 0])

        # 下排：round_corners 的三个圆角半径（含负半径为凹角）
        rounded = []
        caps = []
        for i, (r, col, name) in enumerate([
            (0.00, GOLD, "尖角"),
            (0.22, GREEN_B, "圆角"),
            (-0.12, PINK, "凹角"),
        ]):
            q = RegularPolygram(
                5, density=2, radius=1.02, color=col,
                fill_color=col, fill_opacity=0.25, stroke_width=5
            )
            if r != 0:
                q.round_corners(radius=r)
            q.move_to([-4.2 + i * 4.2, -2.05, 0])
            rounded.append(q)
            c = mt("round_corners(%s)" % r, 16, col)
            c.move_to([-4.2 + i * 4.2, -3.30, 0])
            n = ct(name, 18, WHITE)
            n.move_to([-4.2 + i * 4.2, -3.72, 0])
            caps.extend([c, n])

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(star), FadeIn(poly), FadeIn(stag), FadeIn(ptag),
                  FadeIn(cmpnote), run_time=0.8)
        for q in rounded:
            self.play(Create(q), run_time=0.6)
        self.play(FadeIn(*caps), run_time=0.6)
        self.wait(1.0)
