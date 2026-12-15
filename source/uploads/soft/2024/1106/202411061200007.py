# -*- coding: utf-8 -*-
"""100-2 实证：radius 与边长、内切圆半径的实测数值上屏。"""
import math
import os

os.environ["PATH"] = ("D:/manim-tools/TinyTeX/TinyTeX/bin/windows"
                      + os.pathsep + os.environ.get("PATH", ""))

from manim import *  # noqa: E402


def mix(code, cn, size=20, c1=YELLOW, c2=GREY_B):
    """ASCII 用 Consolas、中文用 STLiti，同基线排列。"""
    b = Text(cn, font="STLiti", font_size=size, color=c2)
    if not code:
        return b
    a = Text(code, font="Consolas", font_size=size, color=c1)
    return VGroup(a, b).arrange(RIGHT, buff=0.14, aligned_edge=DOWN)


class RadiusAndSide(Scene):
    def construct(self):
        title = Text("外接圆、内切圆与边长的实测", font="STLiti",
                     font_size=35, color=WHITE)
        title.to_edge(UP, buff=0.42)

        n, R = 5, 2.0
        side = 2 * R * math.sin(PI / n)
        inrad = R * math.cos(PI / n)

        poly = RegularPolygon(n=n, radius=R, color=BLUE,
                              stroke_width=3.4, fill_opacity=0.10)
        circum = Circle(radius=R, color=RED, stroke_width=2.4)
        incircle = Circle(radius=inrad, color=GREEN, stroke_width=2.4)

        v = poly.get_vertices()
        mid = (v[0] + v[1]) / 2
        side_line = Line(v[0], v[1], color=YELLOW, stroke_width=7)
        radial = DashedLine(ORIGIN, v[0], color=RED, stroke_width=2.2)
        inradial = DashedLine(ORIGIN, mid, color=GREEN, stroke_width=2.2)

        shape = VGroup(poly, circum, incircle, side_line,
                       radial, inradial)
        shape.shift(RIGHT * 1.85)

        panel = VGroup(
            mix("n = 5", "边数", 23, WHITE),
            mix("R = 2.000", "外接圆半径", 23, RED),
            mix("s = %.3f" % side, "实测边长", 23, YELLOW),
            mix("r = %.3f" % inrad, "内切圆半径", 23, GREEN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.20)
        panel.move_to([-4.15, 1.25, 0])

        formula = VGroup(
            mix("s = 2R sin(pi/n)", "边长公式", 21, TEAL, GREY_A),
            mix("r = R cos(pi/n)", "内切圆半径公式", 21, TEAL, GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        formula.move_to([-4.15, -1.45, 0])

        self.play(FadeIn(title), run_time=0.5)
        self.play(Create(poly), run_time=0.9)
        self.play(Create(circum), Create(incircle), run_time=1.1)
        self.play(Create(side_line), Create(radial), Create(inradial),
                  run_time=0.9)
        self.play(FadeIn(panel), FadeIn(formula), run_time=0.8)
        self.wait(2.6)
