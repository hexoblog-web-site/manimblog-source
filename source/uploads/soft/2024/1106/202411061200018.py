# -*- coding: utf-8 -*-
import math
"""100-5 实证：Cutout 挖空多边形，以及 scale(2) 对所有尺寸的等比放大。"""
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


class CutoutAndScale(Scene):
    def construct(self):
        title = Text("Cutout 挖空与 scale 的真实含义", font="STLiti",
                     font_size=35, color=WHITE)
        title.to_edge(UP, buff=0.42)

        n, R = 5, 1.35
        outer = RegularPolygon(n=n, radius=R, color=BLUE, fill_opacity=1)
        inner = RegularPolygon(n=n, radius=R * 0.42, color=BLUE,
                               fill_opacity=1)
        hollow = Cutout(outer, inner, color=BLUE, fill_color=BLUE,
                        fill_opacity=1, stroke_color=YELLOW, stroke_width=2.4)
        big = hollow.copy().scale(2)
        hollow.shift(LEFT * 3.75)
        big.shift(RIGHT * 3.75)

        s0 = 2 * R * math.sin(PI / n)
        r0 = R * math.cos(PI / n)
        rows = VGroup(
            mix("s: %.3f -> %.3f" % (s0, 2 * s0), "边长翻倍", 21, YELLOW),
            mix("R: %.3f -> %.3f" % (R, 2 * R), "外接圆半径翻倍", 21, RED),
            mix("r: %.3f -> %.3f" % (r0, 2 * r0), "内切圆半径翻倍", 21, GREEN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        rows.move_to([0, -2.65, 0])

        note = mix("scale(2)", "等比放大全体点；中心是包围盒中心，不是外心",
                   19, ORANGE, GREY_A)
        note.to_edge(DOWN, buff=0.18)

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(hollow), run_time=0.9)
        self.play(FadeIn(big), run_time=0.9)
        self.play(FadeIn(rows), FadeIn(note), run_time=0.9)
        self.wait(2.6)
