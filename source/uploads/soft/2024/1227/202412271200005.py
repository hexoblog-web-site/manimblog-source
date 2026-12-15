# -*- coding: utf-8 -*-
"""四种动点方式对比：什么时候用哪个。"""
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


class MethodCompare(Scene):
    def construct(self):
        title = cn("四种动点方式，各管什么", 25).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        rows = [
            ("animate.move_to", "起终点之间的直线补间", "两点间移动", BLUE_C),
            ("MoveAlongPath", "沿路径按弧长走", "有轨迹的路径", TEAL_C),
            ("TracedPath", "记录每帧位置连成线", "要看走过的痕迹", RED),
            ("ValueTracker", "数值驱动，可来回改", "参数联动", ORANGE),
        ]
        for i, (name, what, when, col) in enumerate(rows):
            y = 1.85 - i * 1.02
            bar = Rectangle(width=0.1, height=0.78, fill_color=col,
                            fill_opacity=1, stroke_width=0)
            bar.move_to(LEFT * 6.0 + UP * y)
            n = mono(name, 17, col).next_to(bar, RIGHT, buff=0.24)
            w = cn(what, 16, WHITE).next_to(n, RIGHT, buff=0.5)
            wh = cn(when, 15, GREY_B).move_to(RIGHT * 4.6 + UP * y)
            self.play(FadeIn(bar), run_time=0.3)
            self.play(FadeIn(n), run_time=0.3)
            self.play(FadeIn(w), FadeIn(wh), run_time=0.4)

        c0 = cap("move_to / MoveAlongPath / TracedPath / ValueTracker",
                 "前两个管位置，第三个管痕迹，第四个管联动", TEAL_C)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(2.0)
