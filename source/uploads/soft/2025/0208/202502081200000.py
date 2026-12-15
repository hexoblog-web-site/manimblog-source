# -*- coding: utf-8 -*-
"""默认圆弧：angle 是扫描角，不是高度；起点终点落在 +X 与 +Y。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ArcDefault(Scene):
    def construct(self):
        title = cn("默认圆弧：九十度，从 +X 到 +Y", 26).to_edge(
            UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        axes = Axes(x_range=[-1.5, 1.5, 0.5], y_range=[-1.5, 1.5, 0.5],
                    x_length=5, y_length=5, axis_config={"stroke_opacity": 0.5})
        dot_o = Dot(ORIGIN, color=YELLOW, radius=0.08)
        self.play(Create(axes), FadeIn(dot_o), run_time=0.8)

        arc = Arc(color=BLUE_C, stroke_width=5)
        self.play(Create(arc), run_time=1.4)
        c0 = cap("Arc()  ->  angle = TAU / 4",
                 "半径 1，起始 0，扫描九十度", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.4)
        self.play(FadeOut(c0), run_time=0.3)

        d1 = Dot(arc.get_start(), color=RED, radius=0.1)
        d2 = Dot(arc.get_end(), color=GREEN, radius=0.1)
        self.play(FadeIn(d1), FadeIn(d2), run_time=0.5)
        c1 = cap("get_start() / get_end()",
                 "起点 [1,0,0]，终点 [0,1,0]", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.6)
