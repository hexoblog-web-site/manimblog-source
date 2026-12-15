# -*- coding: utf-8 -*-
"""plot_polar_graph 画玫瑰线与心形线：返回 ParametricFunction，需自己上屏。"""
from manim import *
import numpy as np


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class PolarGraphs(Scene):
    def construct(self):
        title = cn("plot_polar_graph：极坐标函数图像", 29).to_edge(
            UP, buff=0.3)
        plane = PolarPlane(size=5.6, radius_max=5.5, radius_step=1,
                           azimuth_step=12,
                           background_line_style=dict(
                               stroke_color=BLUE_D, stroke_width=1.5,
                               stroke_opacity=0.5))
        rose = plane.plot_polar_graph(lambda t: 3 * np.sin(6 * t),
                                      [0, 2 * PI], color=YELLOW,
                                      stroke_width=4)
        heart = plane.plot_polar_graph(lambda t: 2.5 * (1 - np.sin(t)),
                                       [0, 2 * PI], color=RED,
                                       stroke_width=4)
        legend = VGroup(
            mono("r = 3 sin(6 th)", 16, YELLOW),
            cn("六瓣玫瑰线", 15, YELLOW),
            mono("r = 2.5 (1 - sin th)", 16, RED_C),
            cn("心形线 cardioid", 15, RED_C),
        ).arrange(DOWN, buff=0.06, aligned_edge=LEFT).to_corner(DL, buff=0.3)
        note = cap("plot_polar_graph(r_func, theta_range)",
                   "返回 ParametricFunction，必须自己 add/play 才上屏", TEAL_C)
        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(plane), run_time=1.0)
        self.play(LaggedStart(Create(rose), Create(heart),
                              lag_ratio=0.5, run_time=2.0))
        self.play(FadeIn(legend), run_time=0.6)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(2.4)
