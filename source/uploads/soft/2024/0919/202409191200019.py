# -*- coding: utf-8 -*-
"""05 模长与辐角：|z| 是到原点的距离，共轭关于实轴对称。"""
import cmath

from manim import *


def cn(txt, size=24, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=22, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


class ComplexPolar(Scene):
    """3.5 极坐标：画一条半径线和一段圆弧，就把模长、辐角同时标出来了。"""

    def construct(self):
        title = cn("05 模长、辐角与共轭", 34, RED).to_edge(UP, buff=0.3)
        rule = Line(LEFT * 6.6, RIGHT * 6.6, color=BLUE_B,
                    stroke_width=3).next_to(title, DOWN, buff=0.14)
        plane = ComplexPlane(x_range=[-4, 4, 1], y_range=[-4, 4, 1],
                             x_length=6, y_length=6).add_coordinates()
        z = -2 + 2.5j
        zc = z.conjugate()
        O = plane.n2p(0)
        vz = Arrow(O, plane.n2p(z), buff=0, color=BLUE, stroke_width=6)
        vc = DashedLine(O, plane.n2p(zc), dash_length=0.08, stroke_width=3,
                        color=GREEN)
        mirror = DashedLine(plane.n2p(z), plane.n2p(zc), dash_length=0.07,
                            stroke_width=2, color=GREY_B)
        arc = Arc(radius=1.0, start_angle=0, angle=cmath.phase(z),
                  arc_center=O, color=ORANGE, stroke_width=4)
        lz = mono("z = -2 + 2.5i", 22, BLUE).next_to(plane.n2p(z), LEFT, buff=0.2)
        lc = mono("conj(z)", 22, GREEN).next_to(plane.n2p(zc), DL, buff=0.16)
        la = mono("arg", 22, ORANGE)
        la.move_to(O + 1.15 * (0.433 * RIGHT + 0.901 * UP))
        note1 = cn("模长 |z| = %.2f，辐角 = %.1f 度：模长是到原点的距离"
                   % (abs(z), cmath.phase(z) * 180 / PI),
                   22, GREY_B).to_edge(DOWN, buff=0.22)
        note2 = cn("z 与共轭关于实轴对称：虚部变号，模长不变", 22, GREY_B)
        note2.to_edge(DOWN, buff=0.22)
        self.play(FadeIn(title), FadeIn(rule), run_time=0.7)
        self.play(FadeIn(plane), run_time=1.4)
        self.play(GrowArrow(vz), run_time=0.9)
        self.play(Create(arc), FadeIn(la), run_time=0.8)
        self.play(FadeIn(lz), run_time=0.6)
        self.play(FadeIn(note1), run_time=0.6)
        self.wait(2.2)
        self.play(Create(vc), Create(mirror), FadeIn(lc), run_time=1.1)
        self.play(FadeOut(note1), run_time=0.3)
        self.play(FadeIn(note2), run_time=0.6)
        self.wait(2.4)
