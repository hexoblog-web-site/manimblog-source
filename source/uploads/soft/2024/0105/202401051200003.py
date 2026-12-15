# -*- coding: utf-8 -*-
"""029 场景0：大小——Dot 的 radius 决定点径，width = 2 × radius。"""
from manim import *

CN = "STLiti"      # 中文说明专用中文字体
MONO = "Consolas"  # 纯英文/代码等宽字体


class DotRadius(Scene):
    def construct(self):
        self.camera.background_color = "#0d0d1a"

        title = VGroup(
            Text("点怎么画 ① 大小：radius", font=CN, font_size=30,
                 color=YELLOW, warn_missing_font=False),
            Text("width = 2 × radius", font=MONO, font_size=18,
                 color=WHITE, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.45).to_edge(UP, buff=0.4)
        sub = VGroup(
            Text("默认 ", font=CN, font_size=16, color=GREY_B, warn_missing_font=False),
            Text("radius=0.08", font=MONO, font_size=16, color=TEAL, warn_missing_font=False),
            Text("，调 ", font=CN, font_size=16, color=GREY_B, warn_missing_font=False),
            Text("radius", font=MONO, font_size=16, color=TEAL, warn_missing_font=False),
            Text(" 就能改点的大小", font=CN, font_size=16,
                 color=GREY_B, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.06).next_to(title, DOWN, buff=0.18)
        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=GREY_B, warn_missing_font=False),
            Text("Dot(radius=0.24).width = 0.48", font=MONO, font_size=15,
                 color=GREEN, warn_missing_font=False),
            Text(" —— 点径正好是半径的两倍", font=CN, font_size=15,
                 color=GREY_B, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.06).to_edge(DOWN, buff=0.4)

        radii = [0.04, 0.08, 0.24, 0.32, 0.64]
        xs = [-5.2, -3.4, -1.2, 1.6, 4.8]
        cols = [GREY_B, WHITE, TEAL, BLUE, YELLOW]
        dots = VGroup(*[
            Dot(radius=r, color=c).move_to([x, 0.6, 0])
            for r, x, c in zip(radii, xs, cols)
        ])
        caps = VGroup(*[
            VGroup(
                Text("r=", font=MONO, font_size=14, color=c, warn_missing_font=False),
                Text("%.2f" % r, font=MONO, font_size=14, color=c,
                     warn_missing_font=False),
            ).arrange(RIGHT, buff=0.02).next_to(d, DOWN, buff=0.55)
            for r, d, c in zip(radii, dots, cols)
        ])

        self.play(FadeIn(title), FadeIn(sub), FadeIn(note), run_time=0.5)
        self.play(FadeIn(dots, shift=UP * 0.25), FadeIn(caps), run_time=0.8)
        for d in dots:
            self.play(d.animate.scale(1.35), run_time=0.18)
            self.play(d.animate.scale(1 / 1.35), run_time=0.18)
        self.wait(0.8)
