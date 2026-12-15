# -*- coding: utf-8 -*-
"""153-2 实证：VMobject.scale 默认不缩放描边，scale_stroke=True 才同步。"""
from manim import *


class StrokeScale(Scene):
    def circle(self, x, color):
        return Circle(radius=0.8, color=color, stroke_width=7).move_to([x, 1.05, 0])

    def construct(self):
        title = Text("放大 2.2 倍，线宽会跟着变吗？",
                     font_size=30, color=WHITE)
        title.to_edge(UP, buff=0.38)

        left = self.circle(-3.8, BLUE)
        right = self.circle(3.8, ORANGE)
        lc = Text("默认 scale_stroke=False", font_size=20, color=BLUE)
        lc.move_to([-3.8, -1.30, 0])
        rc = Text("scale_stroke=True", font_size=20, color=ORANGE)
        rc.move_to([3.8, -1.30, 0])
        lv = Text("线宽仍是 7", font_size=19, color=GREY_A)
        lv.move_to([-3.8, -1.95, 0])
        rv = Text("线宽变成 15.4", font_size=19, color=GREY_A)
        rv.move_to([3.8, -1.95, 0])

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(left), FadeIn(right),
                  FadeIn(lc), FadeIn(rc), run_time=0.8)
        self.wait(0.4)

        self.play(
            ScaleInPlace(left, 2.2),
            ApplyMethod(right.scale, 2.2, {"scale_stroke": True}),
            run_time=2.0,
        )
        self.play(FadeIn(lv), FadeIn(rv), run_time=0.6)

        note = Text("ScaleInPlace 只吃 scale_factor；改线宽要走 .animate 或 ApplyMethod",
                    font_size=18, color=GREY_B)
        note.move_to([0, -2.65, 0])
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.0)
