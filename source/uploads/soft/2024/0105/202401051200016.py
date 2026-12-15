# -*- coding: utf-8 -*-
"""029 场景4：批量画点与坐标读写——VGroup 点阵 + Dot/Circle 差异 + get_center。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"
PALETTE = [TEAL, BLUE, GREEN, YELLOW, PURPLE, RED]


class DotGrid(Scene):
    def construct(self):
        self.camera.background_color = "#0d0d1a"

        title = VGroup(
            Text("点怎么画 ⑤ 批量画点与坐标", font=CN, font_size=30,
                 color=YELLOW, warn_missing_font=False),
            Text("VGroup + get_center()", font=MONO, font_size=18,
                 color=WHITE, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.45).to_edge(UP, buff=0.4)
        sub = VGroup(
            Text("同半径：", font=CN, font_size=16, color=GREY_B, warn_missing_font=False),
            Text("Dot", font=MONO, font_size=16, color=TEAL, warn_missing_font=False),
            Text(" 实心 / ", font=CN, font_size=16, color=GREY_B, warn_missing_font=False),
            Text("Circle", font=MONO, font_size=16, color=RED, warn_missing_font=False),
            Text(" 空心；点阵可用 VGroup 一次生成", font=CN, font_size=16,
                 color=GREY_B, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.06).next_to(title, DOWN, buff=0.18)
        note = VGroup(
            Text("实测：", font=CN, font_size=14, color=GREY_B, warn_missing_font=False),
            Text("set_points", font=MONO, font_size=14, color=GREEN,
                 warn_missing_font=False),
            Text(" 改几何但不更新 ", font=CN, font_size=14,
                 color=GREY_B, warn_missing_font=False),
            Text("radius", font=MONO, font_size=14, color=GREEN,
                 warn_missing_font=False),
            Text("；改大小用 radius / scale()", font=CN, font_size=14,
                 color=GREY_B, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.05).to_edge(DOWN, buff=0.4)

        solid = Dot(radius=0.45, color=YELLOW).move_to([-4.8, 0.7, 0])
        hollow = Circle(radius=0.45, color=YELLOW).move_to([-2.4, 0.7, 0])
        s_cap = Text("Dot", font=MONO, font_size=16, color=TEAL,
                     warn_missing_font=False).next_to(solid, DOWN, buff=0.35)
        h_cap = Text("Circle", font=MONO, font_size=16, color=RED,
                     warn_missing_font=False).next_to(hollow, DOWN, buff=0.35)

        grid = VGroup(*[
            Dot(radius=0.1, color=PALETTE[i % len(PALETTE)]).move_to(
                [1.4 + (i % 3) * 0.9, 1.7 - (i // 3) * 0.9, 0])
            for i in range(9)
        ])
        grid_cap = Text("VGroup: 3 × 3", font=MONO, font_size=14,
                        color=GREY_B, warn_missing_font=False).next_to(grid, DOWN, buff=0.35)

        coord = VGroup(
            Text("get_center() = ", font=MONO, font_size=15, color=GREY_B,
                 warn_missing_font=False),
            Text("(3.5, 0.0, 0)", font=MONO, font_size=15, color=GREEN,
                 warn_missing_font=False),
        ).arrange(RIGHT, buff=0.05).move_to([3.6, -1.6, 0])

        self.play(FadeIn(title), FadeIn(sub), FadeIn(note), run_time=0.5)
        self.play(FadeIn(VGroup(solid, hollow, s_cap, h_cap)), run_time=0.6)
        self.play(FadeIn(grid, shift=UP * 0.2), FadeIn(grid_cap), run_time=0.6)
        target = grid[4]
        self.play(target.animate.scale(2.5).set_color(YELLOW), run_time=0.5)
        self.play(target.animate.move_to([3.5, 0, 0]), run_time=0.8)
        self.play(FadeIn(coord), run_time=0.4)
        self.wait(0.8)
