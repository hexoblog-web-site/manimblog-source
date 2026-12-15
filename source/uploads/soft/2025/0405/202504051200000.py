# -*- coding: utf-8 -*-
"""同一个 lambda，ax.plot 与 FunctionGraph 的坐标系不同。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class TwoCoords(Scene):
    def construct(self):
        title = cn("同一个 lambda，两条画法", 26).to_edge(UP, buff=0.26)
        ax = Axes(x_range=[-2 * PI, 2 * PI, PI], y_range=[-1.6, 1.6, 1],
                  x_length=9.6, y_length=3.6, tips=False,
                  axis_config={"stroke_width": 2, "color": GREY_B})
        ax.shift(UP * 0.15)
        self.play(FadeIn(title), Create(ax), run_time=1.2)

        legend = VGroup(mono("ax.plot", 18, YELLOW),
                        mono("FunctionGraph", 18, TEAL)).arrange(DOWN, buff=0.14)
        legend.to_corner(UL, buff=0.5).shift(DOWN * 0.5)

        g1 = ax.plot(lambda x: np.sin(x), color=YELLOW, stroke_width=4)
        c1 = cap("g1 = ax.plot(f)", "按 axes 的映射铺开，正好落在轴上")
        self.play(Create(g1), FadeIn(c1), FadeIn(legend), run_time=1.8)
        self.wait(0.9)

        g2 = FunctionGraph(lambda x: np.sin(x), x_range=[-2 * PI, 2 * PI],
                           color=TEAL, stroke_width=4)
        c2 = cap("g2 = FunctionGraph(f)", "画在画面坐标，比轴上那条宽 31%、矮 11%")
        self.play(FadeOut(c1), Create(g2), run_time=1.9)
        self.play(FadeIn(c2), run_time=0.4)
        self.wait(1.5)

        c3 = cap("x_range=[-2*PI, 2*PI]", "两边都不认 axes：图的“米”是画面单位")
        self.play(FadeOut(c2), FadeIn(c3), run_time=0.5)
        self.wait(1.6)
