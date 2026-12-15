# -*- coding: utf-8 -*-
"""153-3 实证：ShrinkToCenter 收缩到自身中心，不是屏幕中心。"""
from manim import *


class ShrinkOwnCenter(Scene):
    def construct(self):
        title = Text("ShrinkToCenter 收缩到谁的中心？",
                     font_size=31, color=WHITE)
        title.to_edge(UP, buff=0.38)

        left = Square(side_length=1.6, color=BLUE, stroke_width=6,
                      fill_color=BLUE, fill_opacity=0.25).move_to([-3.4, 1.1, 0])
        right = Square(side_length=1.6, color=ORANGE, stroke_width=6,
                       fill_color=ORANGE, fill_opacity=0.25).move_to([3.4, -1.1, 0])
        ldot = Dot(radius=0.07, color=WHITE).move_to(left.get_center())
        rdot = Dot(radius=0.07, color=WHITE).move_to(right.get_center())

        guide_l = DashedLine(left.get_center(), ORIGIN,
                             color=GREY_D, stroke_width=1.5)
        guide_r = DashedLine(right.get_center(), ORIGIN,
                             color=GREY_D, stroke_width=1.5)
        origin_dot = Dot(radius=0.055, color=GREY_B).move_to(ORIGIN)
        ocap = Text("屏幕原点", font_size=16, color=GREY_B)
        ocap.next_to(origin_dot, UP, buff=0.12)

        lcap = Text("ShrinkToCenter：自身中心", font_size=19, color=BLUE)
        lcap.move_to([-3.4, 2.30, 0])
        rcap = Text("scale(0.2, about_point=ORIGIN)", font_size=18, color=ORANGE)
        rcap.move_to([3.4, -2.30, 0])

        self.play(FadeIn(title), run_time=0.5)
        self.add(guide_l, guide_r, origin_dot, ocap)
        self.play(FadeIn(VGroup(left, ldot, lcap)),
                  FadeIn(VGroup(right, rdot, rcap)), run_time=0.8)
        self.wait(0.4)

        # 用 0.2 而不是 0，让"停在哪"看得见
        self.play(
            ScaleInPlace(left, 0.2),
            ApplyMethod(right.scale, 0.2, {"about_point": ORIGIN}),
            run_time=1.8,
        )
        self.wait(0.3)

        note = Text("原文说的“向屏幕中心收缩”靠的是 about_point=ORIGIN，不是 ShrinkToCenter",
                    font_size=18, color=GREEN_B)
        note.move_to([0, -3.15, 0])
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.0)
