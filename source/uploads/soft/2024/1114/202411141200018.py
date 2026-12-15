# -*- coding: utf-8 -*-
import math
"""102-5 实证：圆/方/线三类路径，linear 与 smooth 两种速度对照。"""
import os
os.environ["PATH"] = r"D:\manim-tools\TinyTeX\TinyTeX\bin\windows" + os.pathsep + os.environ.get("PATH", "")
from manim import *


class ThreePaths(Scene):
    def construct(self):
        title = Text("三类路径对照：圆 / 方 / 线",
                     font="STLiti", font_size=32, color=WHITE)
        title.to_edge(UP, buff=0.38)

        circle = Circle(radius=1.1, color=BLUE, stroke_width=3).move_to([-4.3, 0.4, 0])
        square = Square(side_length=2.0, color=GREEN_B, stroke_width=3).move_to([0, 0.4, 0])
        line = Line([4.3, -0.7, 0], [4.3, 1.5, 0], color=ORANGE, stroke_width=3)
        paths = [circle, square, line]
        cols = [BLUE, GREEN_B, ORANGE]
        names = ["圆", "方", "线"]
        dots = [Dot(p.point_from_proportion(0), color=c, radius=0.11)
                for p, c in zip(paths, cols)]
        caps = [Text(n, font="STLiti", font_size=20, color=c).move_to([p.get_center()[0], 1.95, 0])
                for p, c, n in zip(paths, cols, names)]

        stage = Text("① linear 匀速", font="STLiti", font_size=22,
                     color=YELLOW).move_to([0, 2.85, 0])
        note1 = Text("linear 匀速 · smooth 两头慢中间快（rate_func 只作用一次）",
                     font="STLiti", font_size=18, color=GREY_A)
        note1.move_to([0, -2.60, 0])
        note2 = Text("point_from_proportion 按弧长取点，三种形状都能匀速走完",
                     font="STLiti", font_size=18, color=GREY_A)
        note2.move_to([0, -3.30, 0])

        self.play(FadeIn(title), FadeIn(stage), run_time=0.5)
        self.play(*[FadeIn(p) for p in paths],
                  *[FadeIn(d) for d in dots],
                  *[FadeIn(c) for c in caps],
                  FadeIn(note1), FadeIn(note2), run_time=0.8)
        self.play(*[MoveAlongPath(d, p, rate_func=linear)
                    for d, p in zip(dots, paths)], run_time=3.0)

        stage2 = Text("② smooth 两头慢中间快", font="STLiti", font_size=22,
                      color=ORANGE).move_to([0, 2.85, 0])
        for d, p in zip(dots, paths):
            d.move_to(p.point_from_proportion(0))
        self.play(Transform(stage, stage2), run_time=0.4)
        self.play(*[MoveAlongPath(d, p, rate_func=smooth)
                    for d, p in zip(dots, paths)], run_time=3.0)
        self.wait(1.0)
