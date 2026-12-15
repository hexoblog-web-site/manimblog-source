# -*- coding: utf-8 -*-
"""04 复数乘法：乘一个复数 = 模长相乘、辐角相加，几何上是旋转加缩放。"""
import cmath

from manim import *


def cn(txt, size=24, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=22, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


class ComplexMul(Scene):
    """3.4 乘法：z 乘 w=1.5e^(i45°)，模长变 1.5 倍、辐角多 45 度。"""

    def construct(self):
        title = cn("04 复数乘法：旋转与缩放", 34, RED).to_edge(UP, buff=0.3)
        rule = Line(LEFT * 6.6, RIGHT * 6.6, color=BLUE_B,
                    stroke_width=3).next_to(title, DOWN, buff=0.14)
        plane = ComplexPlane(x_range=[-3, 3, 1], y_range=[-3, 3, 1],
                             x_length=6, y_length=6).add_coordinates()
        z = 1.2 + 0.8j
        w = 1.5 * cmath.exp(1j * PI / 4)
        p = z * w
        O = plane.n2p(0)
        rings = VGroup(
            Circle(radius=abs(z), color=GREY_D, stroke_width=1.5).move_to(O),
            Circle(radius=abs(p), color=GREY_D, stroke_width=1.5).move_to(O),
        )
        vz = Arrow(O, plane.n2p(z), buff=0, color=BLUE, stroke_width=6)
        vp = Arrow(O, plane.n2p(p), buff=0, color=YELLOW, stroke_width=6)
        arc = Arc(radius=0.9, start_angle=cmath.phase(z),
                  angle=cmath.phase(w), arc_center=O, color=ORANGE,
                  stroke_width=4)
        lz = mono("z = 1.2 + 0.8i", 22, BLUE).next_to(plane.n2p(z), DR, buff=0.16)
        lp = mono("z*w", 22, YELLOW).next_to(plane.n2p(p), RIGHT, buff=0.2)
        la = cn("45 度", 22, ORANGE).move_to(plane.n2p(0) + 1.05 * UP + 0.95 * RIGHT)
        note1 = mono("w = 1.5 * exp(i*PI/4)", 22, YELLOW)
        note1.to_edge(DOWN, buff=0.22)
        note2 = cn("模长 %.2f 变 %.2f，辐角增加 %.0f 度：先转再放大"
                   % (abs(z), abs(p), cmath.phase(w) * 180 / PI),
                   22, GREY_B).to_edge(DOWN, buff=0.22)
        self.play(FadeIn(title), FadeIn(rule), run_time=0.7)
        self.play(FadeIn(plane), run_time=1.4)
        self.play(FadeIn(rings), run_time=0.8)
        self.play(GrowArrow(vz), run_time=0.8)
        self.play(FadeIn(lz), FadeIn(note1), run_time=0.7)
        self.wait(1.8)
        self.play(GrowArrow(vp), run_time=1.0)
        self.play(Create(arc), FadeIn(la), FadeIn(lp), run_time=0.9)
        self.play(FadeOut(note1), run_time=0.3)
        self.play(FadeIn(note2), run_time=0.6)
        self.wait(2.6)
