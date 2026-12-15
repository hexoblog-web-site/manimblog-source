# -*- coding: utf-8 -*-
"""025 场景2：复数平面——继承 NumberPlane，n2p 把复数变成屏幕上的点。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class ComplexPlaneBasics(Scene):
    def construct(self):
        self.camera.background_color = "#0d0d1a"

        title = VGroup(
            Text("坐标系怎么画 ③ 复数平面", font=CN, font_size=30,
                 color=YELLOW, warn_missing_font=False),
            Text("ComplexPlane", font=MONO, font_size=20, color=WHITE,
                 warn_missing_font=False),
        ).arrange(RIGHT, buff=0.4).to_edge(UP, buff=0.4)
        sub = VGroup(
            Text("继承 ", font=CN, font_size=15, color=GREY_B,
                 warn_missing_font=False),
            Text("NumberPlane", font=MONO, font_size=15, color=TEAL,
                 warn_missing_font=False),
            Text("，多了 ", font=CN, font_size=15, color=GREY_B,
                 warn_missing_font=False),
            Text("n2p()", font=MONO, font_size=15, color=TEAL,
                 warn_missing_font=False),
            Text(" 把复数直接映射成点", font=CN, font_size=15,
                 color=GREY_B, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.06).next_to(title, DOWN, buff=0.18)
        note = VGroup(
            Text("实测：", font=CN, font_size=14, color=GREY_B,
                 warn_missing_font=False),
            Text("n2p(2+3j) = [2, 3, 0]", font=MONO, font_size=14,
                 color=GREEN, warn_missing_font=False),
            Text("，实部→x，虚部→y", font=CN, font_size=14,
                 color=GREY_B, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.05).to_edge(DOWN, buff=0.4)

        plane = ComplexPlane(
            x_range=[-4, 4, 1], y_range=[-3, 3, 1],
            x_length=7.2, y_length=5.0,
            background_line_style={"stroke_color": "#3a4a6b",
                                   "stroke_width": 1},
        ).add_coordinates().move_to([0, -0.25, 0])

        complexes = [2 + 1j, -1 + 2j, -2 - 1j, 3 - 2j]
        cols = [YELLOW, TEAL, RED, BLUE]
        dots = VGroup(*[
            Dot(plane.n2p(z), radius=0.09, color=c)
            for z, c in zip(complexes, cols)
        ])
        labels = VGroup(*[
            Text("%s" % str(z).replace("j", "i"), font=MONO,
                 font_size=14, color=c, warn_missing_font=False)
            .next_to(d, UR, buff=0.12)
            for z, d, c in zip(complexes, dots, cols)
        ])

        self.play(FadeIn(title), FadeIn(sub), FadeIn(note), run_time=0.5)
        self.play(Create(plane), run_time=0.9)
        for d, lb in zip(dots, labels):
            self.play(FadeIn(d, scale=0.4), FadeIn(lb), run_time=0.35)
        self.play(dots.animate.scale(1.15), run_time=0.25)
        self.play(dots.animate.scale(1 / 1.15), run_time=0.25)
        self.wait(0.8)
