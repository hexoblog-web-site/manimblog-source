# -*- coding: utf-8 -*-
import math
"""102-1 忠实重做官方 PointMovingOnShapes：Dot + MoveAlongPath + Rotating。"""
import os
os.environ["PATH"] = r"D:\manim-tools\TinyTeX\TinyTeX\bin\windows" + os.pathsep + os.environ.get("PATH", "")
from manim import *


class PathMotionDemo(Scene):
    def construct(self):
        title = Text("官方示例：点怎么沿曲线运动",
                     font="STLiti", font_size=32, color=WHITE)
        title.to_edge(UP, buff=0.38)

        circle = Circle(radius=1.15, color=BLUE, stroke_width=3)
        dot = Dot(ORIGIN, color=YELLOW, radius=0.11)
        dot2 = dot.copy().shift(RIGHT * 1.15)
        line = Line([1.9, 0, 0], [3.9, 0, 0], color=GREY_B, stroke_width=3)
        cap_c = Text("圆", font="STLiti", font_size=19,
                     color=BLUE).next_to(circle, DOWN, buff=0.28)
        cap_l = Text("参考线", font="STLiti", font_size=18,
                     color=GREY_B).next_to(line, DOWN, buff=0.28)

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(dot), FadeIn(line), FadeIn(cap_l), run_time=0.7)
        self.play(GrowFromCenter(circle), FadeIn(cap_c), run_time=1.0)
        self.play(Transform(dot, dot2), run_time=0.8)
        self.play(MoveAlongPath(dot, circle), run_time=2.5, rate_func=linear)
        self.play(Rotating(dot, about_point=[2.2, 0, 0]), run_time=1.5)

        note1 = Text("MoveAlongPath(dot, circle)：点沿圆周走，圆本身不必显示",
                     font="STLiti", font_size=19, color=GREEN_B)
        note1.move_to([0, -2.25, 0])
        note2 = Text("rate_func=linear 才匀速；Rotating 绕指定点持续转一圈",
                     font="STLiti", font_size=19, color=ORANGE)
        note2.move_to([0, -2.85, 0])
        self.play(FadeIn(note1), FadeIn(note2), run_time=0.7)
        self.wait(1.0)
