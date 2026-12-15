# -*- coding: utf-8 -*-
"""第一支：Dot 从 A 沿直线走到 B，标签用 updater 跟随，默认 rate_func。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class PointOnSegment(Scene):
    def construct(self):
        title = cn("动点从 A 沿直线走到 B", 26).to_edge(UP, buff=0.26)
        a = LEFT * 4 + UP * 0.5
        b = RIGHT * 4 + UP * 0.5
        line = Line(a, b, color=BLUE, stroke_width=5)
        ends = VGroup(Dot(a, color=BLUE), Dot(b, color=BLUE))
        la = cn("A", 26, BLUE).next_to(a, DOWN, buff=0.16)
        lb = cn("B", 26, BLUE).next_to(b, DOWN, buff=0.16)
        p = Dot(a, color=RED, radius=0.11)
        lp = cn("P", 26, RED).add_updater(
            lambda m: m.next_to(p, UP, buff=0.12))
        self.play(FadeIn(title), run_time=0.5)
        self.play(Create(line), run_time=1.0)
        self.play(FadeIn(ends, la, lb), run_time=0.6)

        c0 = cap("p = Dot(A, color=RED)",
                 "点先落在起点 A，begin() 时才不会瞬移")
        self.add(p, lp)
        self.play(FadeIn(p), FadeIn(c0), run_time=0.6)
        self.wait(1.2)
        self.play(FadeOut(c0), run_time=0.3)

        c1 = cap("MoveAlongPath(p, line)",
                 "不传 rate_func 时默认 smooth：两头慢、中间快")
        self.play(FadeIn(c1), run_time=0.4)
        self.play(MoveAlongPath(p, line), run_time=4.2)
        self.wait(0.6)
        self.play(FadeOut(c1), run_time=0.3)

        c2 = cap("p.get_center() == line.get_end()",
                 "跑完停在 B，标签靠 updater 一路跟着", TEAL_C)
        self.play(FadeIn(c2), run_time=0.4)
        self.wait(1.6)
