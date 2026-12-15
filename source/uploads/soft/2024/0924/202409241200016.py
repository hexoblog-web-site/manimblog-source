# -*- coding: utf-8 -*-
"""buff 控制括号与目标的间距，sharpness 控制尖角直线段长度。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class BuffAndSharpness(Scene):
    def construct(self):
        title = cn("buff 管间距，sharpness 管尖角", 30).to_edge(
            UP, buff=0.3)
        self.play(FadeIn(title), run_time=0.5)
        rows = []
        for i, buff in enumerate([0.0, 0.2, 0.6]):
            y = 1.5 - i * 1.3
            ln = Line([-2.4, y, 0], [2.4, y, 0]).set_color(ORANGE)
            br = Brace(ln, buff=buff, direction=DOWN)
            lab = mono("buff=" + str(buff), 18, TEAL_C).next_to(
                ln, RIGHT, buff=0.3)
            rows.append((ln, br, lab))
        self.play(*[FadeIn(o) for row in rows for o in row], run_time=1.0)
        c0 = cap("Brace(line, buff=0.0 / 0.2 / 0.6)",
                 "默认 0.2，越大括号离线段越远")
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("(target_width*sharpness - 0.90552)/2",
                 "sharpness 决定尖角处直线段长度", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.6)
