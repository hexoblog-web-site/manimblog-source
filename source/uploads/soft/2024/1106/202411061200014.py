# -*- coding: utf-8 -*-
import math
"""100-4 实证：边数递增时控制点数怎么变，以及向圆的 Transform。"""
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


class TowardsCircle(Scene):
    def construct(self):
        title = Text("边数递增：多边形怎样趋近圆", font="STLiti",
                     font_size=35, color=WHITE)
        title.to_edge(UP, buff=0.42)

        poly = RegularPolygon(n=3, radius=2.1, color=BLUE,
                              stroke_width=3.4, fill_opacity=0.16)
        poly.shift(LEFT * 1.4)

        info = VGroup(
            mix("n = 3", "边数", 25, BLUE),
            mix("pts = 12", "采样点数", 23, TEAL),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        info.move_to(RIGHT * 3.9 + UP * 0.55)

        formula = mix("s = 2R sin(pi/n)", "半径不变时边长趋于零", 22,
                      ORANGE, GREY_A)
        formula.move_to(RIGHT * 3.9 + DOWN * 1.35)

        self.play(FadeIn(title), run_time=0.5)
        self.play(Create(poly), FadeIn(info), FadeIn(formula), run_time=0.9)

        steps = [4, 5, 6, 8, 12, 24]
        colors = [TEAL, GREEN, YELLOW, ORANGE, RED, PURPLE]
        for n, col in zip(steps, colors):
            newp = RegularPolygon(n=n, radius=2.1, color=col,
                                  stroke_width=3.4,
                                  fill_color=col, fill_opacity=0.16)
            newp.shift(LEFT * 1.4)
            newinfo = VGroup(
                mix("n = %d" % n, "边数", 25, col),
                mix("pts = %d" % len(newp.points),
                    "采样点数", 23, TEAL),
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
            newinfo.move_to(RIGHT * 3.9 + UP * 0.55)
            self.play(Transform(poly, newp),
                      Transform(info, newinfo), run_time=0.62)

        circle = Circle(radius=2.1, color=GREEN, stroke_width=3.4,
                        fill_color=GREEN, fill_opacity=0.16)
        circle.shift(LEFT * 1.4)
        final_info = VGroup(
            mix("n = inf", "极限是圆", 25, GREEN),
            mix("pts = 32", "圆的采样点数", 23, TEAL),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        final_info.move_to(RIGHT * 3.9 + UP * 0.55)
        self.play(Transform(poly, circle), Transform(info, final_info),
                  run_time=1.1)
        self.wait(2.0)
