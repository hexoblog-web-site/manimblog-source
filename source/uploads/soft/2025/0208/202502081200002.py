# -*- coding: utf-8 -*-
"""num_components 决定二次贝塞尔段数，点数是 3n+2 量级。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ArcComponents(Scene):
    def construct(self):
        title = cn("num_components 管弧的段数", 26).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        specs = [(2, BLUE_C), (4, TEAL_C), (9, ORANGE)]
        arcs = VGroup()
        for n, col in specs:
            arcs.add(Arc(radius=1.2, angle=PI * 1.4,
                         num_components=n, color=col, stroke_width=4))
        arcs.arrange(RIGHT, buff=1.6).shift(DOWN * 0.4)
        self.play(LaggedStart(*[Create(a) for a in arcs], lag_ratio=0.2),
                  run_time=1.6)

        reads = VGroup()
        for i, (n, col) in enumerate(specs):
            cnt = len(arcs[i].points)
            t = VGroup(
                mono("n = %d" % n, 17, col),
                cn("点数 %d" % cnt, 15, col),
            ).arrange(DOWN, buff=0.05)
            t.move_to(arcs[i].get_center() + DOWN * 1.9)
            reads.add(t)
        self.play(FadeIn(reads), run_time=0.6)

        c0 = cap("num_components = 2 / 4 / 9",
                 "段数越大越圆滑，点数是 3 倍段数上下", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
