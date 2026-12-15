# -*- coding: utf-8 -*-
"""042 场景1：ArcBetweenPoints 由起点/终点 + angle 或 radius 定弧。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class ArcBetweenPointsDemo(Scene):
    """两端固定：angle 越大弧越弯；radius 越大弧越平；同时设时 radius 生效。"""

    def construct(self):
        title = VGroup(
            Text("两点定弧 ArcBetweenPoints：", font=CN, font_size=28, color=BLUE_B),
            Text("start / end + angle | radius", font=MONO, font_size=16,
                 color=YELLOW),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.32)
        sub = Text("起点与终点固定，只改弯曲程度；angle 与 radius 二选一",
                   font=CN, font_size=16, color=GREY_A).next_to(title, DOWN, buff=0.16)
        self.play(FadeIn(title, shift=DOWN * 0.12), FadeIn(sub), run_time=0.7)

        s, e = LEFT * 0.65, RIGHT * 0.65
        cfgs = [
            ("radius=0.9", {"radius": 0.9}, BLUE_B, "半径小 → 弧更弯"),
            ("radius=2.2", {"radius": 2.2}, TEAL, "半径大 → 弧更平"),
            ("angle=PI/2", {"angle": PI / 2}, PURPLE_B, "angle 越大 → 弧越长"),
            ("angle=PI", {"angle": PI}, ORANGE, "半圆：两端为直径"),
        ]
        cells = VGroup()
        for lab, kw, col, note in cfgs:
            d1 = Dot(s, radius=0.075, color=BLUE_B)
            d2 = Dot(e, radius=0.075, color=RED_B)
            arc = ArcBetweenPoints(s, e, color=col, stroke_width=6, **kw)
            tag = Text(lab, font=MONO, font_size=14, color=col)
            cap = Text(note, font=CN, font_size=13, color=GREY_A)
            inner = VGroup(arc, d1, d2)
            cells.add(VGroup(tag, inner, cap).arrange(DOWN, buff=0.14))
        cells.arrange_in_grid(rows=2, cols=2, buff=(1.0, 1.6)).move_to(DOWN * 0.35)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in cells],
                              lag_ratio=0.18), run_time=1.6)

        # 同时设 angle 与 radius：实测 radius 生效
        both = VGroup(
            Text("同时设 angle=PI 与 radius=0.9 时：", font=CN, font_size=16,
                 color=GREY_A),
            Text("radius", font=MONO, font_size=16, color=YELLOW),
            Text(" 生效，angle 被反算，", font=CN, font_size=16, color=GREY_A),
            Text("get_start()/get_end()", font=MONO, font_size=14, color=TEAL),
            Text(" 仍等于两端点。", font=CN, font_size=16, color=GREY_A),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 2.95)
        self.play(FadeIn(both), run_time=0.6)
        tip = VGroup(
            Text("注意：原稿把参数写成 raduis 是笔误，0.22.1 的真实参数名是 radius",
                 font=CN, font_size=15, color=RED_B),
        ).move_to(DOWN * 3.4)
        self.play(FadeIn(tip), run_time=0.5)
        self.wait(2.2)
