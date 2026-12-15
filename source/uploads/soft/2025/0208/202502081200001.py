# -*- coding: utf-8 -*-
"""angle 管扫多少：九十 / 一百八 / 二百七 / 整圈。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ArcAngles(Scene):
    def construct(self):
        title = cn("angle 是扫描角，不是高度", 26).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        specs = [
            (PI / 2, BLUE_C, "90"),
            (PI, TEAL_C, "180"),
            (3 * PI / 2, ORANGE, "270"),
            (TAU, YELLOW, "360"),
        ]
        arcs = VGroup()
        for ang, col, _ in specs:
            arcs.add(Arc(radius=0.9, angle=ang, color=col, stroke_width=4))
        arcs.arrange(RIGHT, buff=0.9).shift(DOWN * 0.3)
        for a in arcs:
            dot = Dot(a.get_arc_center(), color=GREY_B, radius=0.05)
            a.add(dot)
        self.play(LaggedStart(*[Create(a) for a in arcs], lag_ratio=0.18),
                  run_time=1.8)

        nums = VGroup(*[
            mono(n + " deg", 17, col).next_to(a, DOWN, buff=0.3)
            for a, (_, col, n) in zip(arcs, specs)
        ])
        self.play(FadeIn(nums), run_time=0.5)

        c0 = cap("angle = PI/2 / PI / 3PI/2 / TAU",
                 "从起始角逆时针扫过的弧度", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
