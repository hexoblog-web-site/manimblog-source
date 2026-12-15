# -*- coding: utf-8 -*-
"""029 场景1：颜色——Dot 的 color / set_color / fill_opacity。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class DotColor(Scene):
    def construct(self):
        self.camera.background_color = "#0d0d1a"

        title = VGroup(
            Text("点怎么画 ② 颜色：color", font=CN, font_size=30,
                 color=YELLOW, warn_missing_font=False),
            Text("Dot(color=RED).color = #FC6255", font=MONO, font_size=16,
                 color=WHITE, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.45).to_edge(UP, buff=0.4)
        sub = VGroup(
            Text("一个 ", font=CN, font_size=16, color=GREY_B, warn_missing_font=False),
            Text("Text", font=MONO, font_size=16, color=TEAL, warn_missing_font=False),
            Text(" 只能指定一个字体：中文用 ", font=CN, font_size=16,
                 color=GREY_B, warn_missing_font=False),
            Text("STLiti", font=MONO, font_size=16, color=TEAL, warn_missing_font=False),
            Text("，色号用 ", font=CN, font_size=16, color=GREY_B, warn_missing_font=False),
            Text("Consolas", font=MONO, font_size=16, color=TEAL, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.06).next_to(title, DOWN, buff=0.18)
        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=GREY_B, warn_missing_font=False),
            Text("fill_opacity", font=MONO, font_size=15, color=GREEN,
                 warn_missing_font=False),
            Text(" 默认 1.0（实心），也可以改半透明", font=CN, font_size=15,
                 color=GREY_B, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.06).to_edge(DOWN, buff=0.4)

        cols = [("RED", RED), ("GREEN", GREEN), ("BLUE", BLUE),
                ("YELLOW", YELLOW), ("PURPLE", PURPLE)]
        dots = VGroup(*[
            Dot(radius=0.42, color=c).move_to([(i - 2) * 2.4, 0.7, 0])
            for i, (_, c) in enumerate(cols)
        ])
        caps = VGroup(*[
            Text(n, font=MONO, font_size=20, color=c,
                 warn_missing_font=False).next_to(d, DOWN, buff=0.4)
            for (n, c), d in zip(cols, dots)
        ])

        self.play(FadeIn(title), FadeIn(sub), FadeIn(note), run_time=0.5)
        for d, cap in zip(dots, caps):
            self.play(FadeIn(d), FadeIn(cap, shift=UP * 0.2), run_time=0.35)
        self.play(dots[4].animate.set_color(WHITE).set_fill(opacity=0.35), run_time=0.6)
        self.play(dots[4].animate.set_color(PURPLE).set_fill(opacity=1.0), run_time=0.6)
        self.wait(0.8)
