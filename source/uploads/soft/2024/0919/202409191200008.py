# -*- coding: utf-8 -*-
"""02 复数点标记：n2p 复数转画面坐标，p2n 再还原成复数。"""
from manim import *


def cn(txt, size=24, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=22, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def zf(z):
    """把复数写成 3 + 2i 这种便于阅读的形式。"""
    sign = "+" if z.imag >= 0 else "-"
    return "%g %s %gi" % (z.real, sign, abs(z.imag))


class ComplexPointMark(Scene):
    """3.2 标点：n2p 只认 Python 复数，传 (3, 2) 这种元组会直接 TypeError。"""

    def construct(self):
        title = cn("02 在复数平面上标出复数点", 34, RED).to_edge(UP, buff=0.3)
        rule = Line(LEFT * 6.6, RIGHT * 6.6, color=BLUE_B,
                    stroke_width=3).next_to(title, DOWN, buff=0.14)
        plane = ComplexPlane(x_range=[-5, 5, 1], y_range=[-5, 5, 1],
                             x_length=5.8, y_length=5.8).add_coordinates()
        zs = [3 + 2j, -4 - 2j, 2 - 2.5j]
        cols = [YELLOW, RED, GREEN]
        offs = [UR, DL, RIGHT]
        dots = VGroup(*[Dot(plane.n2p(z), radius=0.11, color=c)
                        for z, c in zip(zs, cols)])
        labs = VGroup(*[mono("z = " + zf(z), 22, c).next_to(d, o, buff=0.18)
                        for z, c, d, o in zip(zs, cols, dots, offs)])
        note = cn("先 n2p 把复数换成画面坐标再标点，p2n 能把点反推回复数",
                  22, GREY_B).to_edge(DOWN, buff=0.22)
        rb = mono("p2n(dot) -> " + zf(plane.p2n(dots[0].get_center())), 22, TEAL)
        rb.to_edge(DOWN, buff=0.22)
        self.play(FadeIn(title), FadeIn(rule), run_time=0.7)
        self.play(FadeIn(plane), run_time=1.5)
        self.play(LaggedStart(*[GrowFromCenter(d) for d in dots],
                              lag_ratio=0.2, run_time=1.1))
        self.play(LaggedStart(*[FadeIn(x) for x in labs], lag_ratio=0.2,
                              run_time=0.9))
        self.play(FadeIn(note), run_time=0.6)
        self.wait(2.2)
        self.play(FadeOut(note), run_time=0.4)
        self.play(FadeIn(rb), run_time=0.5)
        self.wait(2.0)
