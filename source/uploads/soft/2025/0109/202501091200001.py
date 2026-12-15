# -*- coding: utf-8 -*-
"""SurroundingRectangle：buff 控制框与内容间距，默认 0.1，width=内容宽+2*buff。"""
import os
os.environ["PATH"] = os.pathsep.join([
    "D:/manim-tools/TinyTeX/TinyTeX/bin/windows", os.environ.get("PATH", "")])
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class BuffCompare(Scene):
    def construct(self):
        title = cn("buff 决定框与内容多远", 26).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        specs = [(0.05, BLUE_C, "buff = 0.05"), (0.1, YELLOW, "buff = 0.1"),
                 (0.3, ORANGE, "buff = 0.3")]
        rows = VGroup()
        for buff, col, _ in specs:
            tex = MathTex("f(x)g(x)").scale(0.8)
            box = SurroundingRectangle(tex, buff=buff, color=col,
                                       stroke_width=3)
            rows.add(VGroup(tex, box))
        rows.arrange(DOWN, buff=0.65).shift(UP * 0.3)
        self.play(*[Write(row[0]) for row in rows], run_time=1.2)
        self.play(*[Create(row[1]) for row in rows], run_time=1.0)

        labels = VGroup(*[
            mono(t, 16, col).next_to(row, LEFT, buff=0.4)
            for row, (_, col, t) in zip(rows, specs)
        ])
        self.play(FadeIn(labels), run_time=0.5)

        c0 = cap("width = content.width + 2*buff",
                 "三行 buff 递增，框与公式的间距随之变大", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(2.2)
