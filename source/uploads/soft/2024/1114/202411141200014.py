# -*- coding: utf-8 -*-
import math
"""102-4 实证：pointwise_become_partial 按贝塞尔曲线段插值，点数按段数跳变。"""
import os
os.environ["PATH"] = r"D:\manim-tools\TinyTeX\TinyTeX\bin\windows" + os.pathsep + os.environ.get("PATH", "")
from manim import *


class PartialPoints(Scene):
    def construct(self):
        title = Text("点沿曲线走：轨迹按曲线段长出来",
                     font="STLiti", font_size=30, color=WHITE)
        title.to_edge(UP, buff=0.38)

        circle = Circle(radius=1.35, color=GREY_B, stroke_width=2).shift(UP * 0.35)
        alpha = ValueTracker(0)
        trace = VMobject(color=GREEN_B, stroke_width=5)
        trace.add_updater(
            lambda m: m.pointwise_become_partial(circle, 0, alpha.get_value()))
        head = Dot(color=YELLOW, radius=0.11)
        head.add_updater(lambda m: m.move_to(trace.get_end()))
        count = DecimalNumber(0, num_decimal_places=0, font_size=30, color=ORANGE)
        count.move_to([0, -1.75, 0])
        count.add_updater(lambda m: m.set_value(len(trace.points)))

        cap = Text("pointwise_become_partial(path, 0, a)：按曲线段取 0~a 的部分",
                   font="STLiti", font_size=18, color=BLUE)
        cap.move_to([0, -2.40, 0])
        note = Text("点数按段数跳变：4 → 8 → 12 → 16，这正是 Create 的底机制",
                    font="STLiti", font_size=18, color=ORANGE)
        note.move_to([0, -3.20, 0])

        self.play(FadeIn(title), FadeIn(circle), run_time=0.6)
        self.add(trace, head, count)
        self.play(FadeIn(cap), run_time=0.5)
        self.play(alpha.animate.set_value(1), run_time=4.0)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.0)
