# -*- coding: utf-8 -*-
"""03 复数加减法：加法是平行四边形，减法是 b 指向 a 的向量。"""
from manim import *


def cn(txt, size=24, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=22, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


class ComplexAddSub(Scene):
    """3.3 加减法：先看 a+b 的平行四边形，再看 a-b 这条从 b 指向 a 的向量。"""

    def construct(self):
        title = cn("03 复数加减法的几何意义", 34, RED).to_edge(UP, buff=0.3)
        rule = Line(LEFT * 6.6, RIGHT * 6.6, color=BLUE_B,
                    stroke_width=3).next_to(title, DOWN, buff=0.14)
        plane = ComplexPlane(x_range=[-1, 6, 1], y_range=[-1, 6, 1],
                             x_length=5.6, y_length=5.6).add_coordinates()
        O = plane.n2p(0)
        a, b = 3 + 1j, 1 + 2j
        c = a + b
        va = Arrow(O, plane.n2p(a), buff=0, color=BLUE, stroke_width=5)
        vb = Arrow(O, plane.n2p(b), buff=0, color=GREEN, stroke_width=5)
        vc = Arrow(O, plane.n2p(c), buff=0, color=YELLOW, stroke_width=5)
        la = mono("a = 3 + i", 22, BLUE).next_to(plane.n2p(a), DR, buff=0.16)
        lb = mono("b = 1 + 2i", 22, GREEN).next_to(plane.n2p(b), UL, buff=0.18)
        lc = mono("a + b = 4 + 3i", 22, YELLOW).next_to(plane.n2p(c), UR, buff=0.16)
        dash = VGroup(
            DashedLine(plane.n2p(a), plane.n2p(c), dash_length=0.07,
                       stroke_width=2, color=GREY_B),
            DashedLine(plane.n2p(b), plane.n2p(c), dash_length=0.07,
                       stroke_width=2, color=GREY_B),
        )
        note1 = cn("实部加实部、虚部加虚部，几何上就是两个向量首尾相接",
                   22, GREY_B).to_edge(DOWN, buff=0.22)
        note2 = cn("a - b 是从 b 指向 a 的向量，这里等于 2 - i", 22, GREY_B)
        note2.to_edge(DOWN, buff=0.22)
        self.play(FadeIn(title), FadeIn(rule), run_time=0.7)
        self.play(FadeIn(plane), run_time=1.4)
        self.play(GrowArrow(va), GrowArrow(vb), run_time=1.2)
        self.play(GrowArrow(vc), run_time=0.9)
        self.play(Create(dash), run_time=0.8)
        self.play(FadeIn(la), FadeIn(lb), FadeIn(lc), run_time=0.8)
        self.play(FadeIn(note1), run_time=0.6)
        self.wait(2.4)
        self.play(FadeOut(la), FadeOut(lb), FadeOut(lc), FadeOut(dash),
                  run_time=0.6)
        vd = Arrow(plane.n2p(b), plane.n2p(a), buff=0, color=RED,
                   stroke_width=5)
        self.play(GrowArrow(vd), FadeOut(note1), run_time=0.7)
        self.play(FadeIn(note2), run_time=0.5)
        self.wait(2.2)
