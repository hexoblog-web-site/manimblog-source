# -*- coding: utf-8 -*-
"""start_handle 管前半段的切线，end_handle 管后半段，两者互不越界。"""
import numpy as np
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class HandlePull(Scene):
    def construct(self):
        title = cn("两个 handle 各管曲线的一半", 26)
        self.play(FadeIn(title.to_edge(UP, buff=0.26)), run_time=0.5)
        A = np.array([-3.4, -1.4, 0.0])
        B = np.array([3.4, -1.4, 0.0])
        ends = VGroup(Dot(A, color=WHITE, radius=0.085),
                      Dot(B, color=WHITE, radius=0.085))
        self.play(FadeIn(ends), run_time=0.5)

        h1a = np.array([-1.8, 1.9, 0.0])
        h2a = np.array([1.5, -0.8, 0.0])
        ca = CubicBezier(A, h1a, h2a, B, color=BLUE_C, stroke_width=5)
        fa = VGroup(
            Line(A, h1a, stroke_width=2, stroke_color=BLUE_D),
            Line(B, h2a, stroke_width=2, stroke_color=BLUE_D),
            Dot(h1a, color=BLUE_B, radius=0.07),
            Dot(h2a, color=BLUE_B, radius=0.07),
        )
        self.play(Create(ca), run_time=1.2)
        self.play(FadeIn(fa), run_time=0.5)
        c0 = cap("start_handle = (-1.8, 1.9)",
                 "起点附近的切线被拉向 H1，前段先翘起来")
        self.play(FadeIn(c0), run_time=0.4)
        self.wait(2.0)
        self.play(FadeOut(c0), run_time=0.3)

        h1b = np.array([-1.5, -0.8, 0.0])
        h2b = np.array([1.8, 1.9, 0.0])
        cb = CubicBezier(A, h1b, h2b, B, color=ORANGE, stroke_width=5)
        fb = VGroup(
            Line(A, h1b, stroke_width=2, stroke_color=ORANGE),
            Line(B, h2b, stroke_width=2, stroke_color=ORANGE),
            Dot(h1b, color=ORANGE, radius=0.07),
            Dot(h2b, color=ORANGE, radius=0.07),
        )
        self.play(Create(cb), run_time=1.2)
        self.play(FadeIn(fb), run_time=0.5)
        c1 = cap("end_handle = (1.8, 1.9)", "只把末端拽高，前段几乎不动", TEAL_C)
        self.play(FadeIn(c1), run_time=0.4)
        self.wait(2.0)
        self.play(FadeOut(c1), run_time=0.3)
        c2 = cap("add_cubic_bezier_curve(A, H1, H2, B)",
                 "两个控制点各自支配一头，想要 S 形就反着抬")
        self.play(FadeIn(c2), run_time=0.4)
        self.wait(2.2)
