# -*- coding: utf-8 -*-
"""029 场景3：边框与内部——AnnotationDot 的 stroke_color / fill_color。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class DotAnnotation(Scene):
    def construct(self):
        self.camera.background_color = "#0d0d1a"

        title = VGroup(
            Text("点怎么画 ④ 边框和内部：AnnotationDot", font=CN, font_size=28,
                 color=YELLOW, warn_missing_font=False),
            Text("stroke_color + fill_color", font=MONO, font_size=16,
                 color=WHITE, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.4).to_edge(UP, buff=0.4)
        sub = VGroup(
            Text("注释场景专用：外框与内部可以分别设色，默认 ", font=CN, font_size=16,
                 color=GREY_B, warn_missing_font=False),
            Text("radius=0.104, stroke_width=5", font=MONO, font_size=15,
                 color=TEAL, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.06).next_to(title, DOWN, buff=0.18)
        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=GREY_B, warn_missing_font=False),
            Text("stroke_width", font=MONO, font_size=15, color=GREEN,
                 warn_missing_font=False),
            Text(" 控制外框粗细，", font=CN, font_size=15,
                 color=GREY_B, warn_missing_font=False),
            Text("stroke_color", font=MONO, font_size=15, color=GREEN,
                 warn_missing_font=False),
            Text("/", font=MONO, font_size=15, color=GREY_B, warn_missing_font=False),
            Text("fill_color", font=MONO, font_size=15, color=GREEN,
                 warn_missing_font=False),
            Text(" 各管一边", font=CN, font_size=15,
                 color=GREY_B, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.05).to_edge(DOWN, buff=0.4)

        specs = [
            (2, RED, GREEN),
            (10, BLUE, YELLOW),
            (20, YELLOW, RED),
            (40, GREEN, PURPLE),
        ]
        dots = VGroup(*[
            AnnotationDot(radius=0.3, stroke_width=w,
                          stroke_color=sc, fill_color=fc).move_to([(i - 1.5) * 3.0, 0.7, 0])
            for i, (w, sc, fc) in enumerate(specs)
        ])
        caps = VGroup(*[
            VGroup(
                Text("w=", font=MONO, font_size=13, color=c, warn_missing_font=False),
                Text(str(w), font=MONO, font_size=13, color=c, warn_missing_font=False),
            ).arrange(RIGHT, buff=0.02).next_to(d, DOWN, buff=0.75)
            for (w, sc, c), d in zip(specs, dots)
        ])

        self.play(FadeIn(title), FadeIn(sub), FadeIn(note), run_time=0.5)
        for d, cap in zip(dots, caps):
            self.play(GrowFromCenter(d), FadeIn(cap), run_time=0.4)
        self.play(dots[3].animate.scale(1.25), run_time=0.5)
        self.play(dots[3].animate.scale(1 / 1.25), run_time=0.5)
        self.wait(0.8)
