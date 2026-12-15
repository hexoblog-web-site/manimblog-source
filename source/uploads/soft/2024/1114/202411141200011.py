# -*- coding: utf-8 -*-
import math
"""102-3 实证：ValueTracker 只提供数值，Dot 与 DecimalNumber 用 updater 读值定位。"""
import os
os.environ["PATH"] = r"D:\manim-tools\TinyTeX\TinyTeX\bin\windows" + os.pathsep + os.environ.get("PATH", "")
from manim import *


class ValueTrackerDrive(Scene):
    def construct(self):
        title = Text("ValueTracker 驱动：数值变，位置跟着变",
                     font="STLiti", font_size=30, color=WHITE)
        title.to_edge(UP, buff=0.38)

        t = ValueTracker(-3)
        axis = NumberLine(x_range=[-4, 4, 1], length=9,
                          color=GREY_B, stroke_width=2).shift(UP * 0.7)

        dot = Dot(color=RED, radius=0.12)
        dot.add_updater(lambda m: m.move_to(axis.n2p(t.get_value())))
        label = DecimalNumber(-3, num_decimal_places=1,
                              font_size=30, color=YELLOW)
        label.add_updater(
            lambda m: m.set_value(t.get_value()).next_to(
                axis.n2p(t.get_value()), UP, buff=0.4))

        cap = Text("dot / label 都挂 updater，每帧读取 tracker 的值",
                   font="STLiti", font_size=19, color=GREEN_B)
        cap.move_to([0, -1.60, 0])
        cap2 = Text("tracker.animate.set_value() 把数值变化做成动画",
                    font="STLiti", font_size=19, color=BLUE)
        cap2.move_to([0, -2.30, 0])

        self.play(FadeIn(title), FadeIn(axis), run_time=0.7)
        self.add(dot, label)
        self.play(FadeIn(cap), FadeIn(cap2), run_time=0.6)
        self.play(t.animate.set_value(3), run_time=3.0)
        self.play(t.animate.set_value(-1), run_time=2.0)

        note = Text("tracker 本身不可见，只提供数值；位置由 updater 算出来",
                    font="STLiti", font_size=18, color=ORANGE)
        note.move_to([0, -3.20, 0])
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.0)
