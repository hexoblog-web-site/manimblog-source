# -*- coding: utf-8 -*-
"""025 场景4：极坐标系 PolarPlane——半径/角度网格与坐标标签。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class PolarPlaneBasics(Scene):
    def construct(self):
        self.camera.background_color = "#0d0d1a"

        title = VGroup(
            Text("坐标系怎么画 ⑤ 极坐标系", font=CN, font_size=30,
                 color=YELLOW, warn_missing_font=False),
            Text("PolarPlane", font=MONO, font_size=20, color=WHITE,
                 warn_missing_font=False),
        ).arrange(RIGHT, buff=0.4).to_edge(UP, buff=0.4)
        sub = VGroup(
            Text("用 ", font=CN, font_size=15, color=GREY_B,
                 warn_missing_font=False),
            Text("半径 + 角度", font=CN, font_size=15, color=TEAL,
                 warn_missing_font=False),
            Text(" 定位，导航类系统常用；关键参数 ", font=CN,
                 font_size=15, color=GREY_B, warn_missing_font=False),
            Text("radius_max / size / azimuth_step", font=MONO,
                 font_size=13, color=TEAL, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.06).next_to(title, DOWN, buff=0.18)
        note = VGroup(
            Text("实测：radius_max 等只在构造签名中，实例读到 ", font=CN,
                 font_size=13, color=GREY_B, warn_missing_font=False),
            Text("radius_config", font=MONO, font_size=13, color=GREEN,
                 warn_missing_font=False),
            Text("；取点用 ", font=CN, font_size=13, color=GREY_B,
                 warn_missing_font=False),
            Text("c2p(r, theta)", font=MONO, font_size=13, color=GREEN,
                 warn_missing_font=False),
        ).arrange(RIGHT, buff=0.05).to_edge(DOWN, buff=0.4)

        plane = PolarPlane(
            radius_max=3, size=5.4, radius_step=1, azimuth_step=8,
            azimuth_units="PI radians", azimuth_label_font_size=18,
            background_line_style={"stroke_color": BLUE_D,
                                   "stroke_width": 1.3},
            radius_config={"stroke_color": TEAL, "stroke_width": 1.6,
                           "include_ticks": True, "include_tip": False},
        ).add_coordinates().move_to([0, -0.2, 0])

        core = Dot(ORIGIN, radius=0.08, color=YELLOW)
        # c2p(r, θ) 把极坐标点变成屏幕坐标（实测返回 3 维数组）
        p = plane.c2p(2, PI / 4)
        marker = Dot(p, radius=0.1, color=RED)
        mcap = Text("(r=2, PI/4)", font=MONO, font_size=14,
                    color=RED, warn_missing_font=False).next_to(marker, UR, buff=0.12)

        self.play(FadeIn(title), FadeIn(sub), FadeIn(note), run_time=0.5)
        self.play(Create(plane), FadeIn(core), run_time=1.0)
        self.play(FadeIn(marker), FadeIn(mcap), run_time=0.4)
        self.play(marker.animate.scale(1.5), run_time=0.25)
        self.play(marker.animate.scale(1 / 1.5), run_time=0.25)
        self.wait(0.8)
