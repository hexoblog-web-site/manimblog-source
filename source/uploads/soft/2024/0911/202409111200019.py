# -*- coding: utf-8 -*-
"""set_points_smoothly 穿过每个点并抹平拐角；两段贝塞尔就能拼出爱心。"""
import numpy as np
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class SmoothPath(Scene):
    def construct(self):
        title = cn("set_points_smoothly：过点，还要顺滑", 26)
        self.play(FadeIn(title.to_edge(UP, buff=0.26)), run_time=0.5)
        pts = [np.array([-3.8, -0.9, 0.0]), np.array([-1.9, 1.5, 0.0]),
               np.array([0.0, -1.3, 0.0]), np.array([1.9, 1.5, 0.0]),
               np.array([3.8, -0.9, 0.0])]
        dots = VGroup(*[Dot(p, color=WHITE, radius=0.075) for p in pts])
        self.play(FadeIn(dots), run_time=0.5)
        poly = VMobject(stroke_color=GREY_B, stroke_width=3)
        poly.set_points_as_corners(pts)
        self.play(Create(poly), run_time=1.0)
        c0 = cap("set_points_as_corners(pts)", "过点，但每段都是直线，拐角很硬")
        self.play(FadeIn(c0), run_time=0.4)
        self.wait(1.9)
        self.play(FadeOut(c0, poly), run_time=0.4)
        smooth = VMobject(stroke_color=BLUE_C, stroke_width=5)
        smooth.set_points_smoothly(pts)
        self.play(Create(smooth), run_time=1.4)
        c1 = cap("set_points_smoothly(pts)",
                 "先当拐角铺点，再 make_smooth 调 handle", TEAL_C)
        self.play(FadeIn(c1), run_time=0.4)
        self.wait(2.0)
        self.play(FadeOut(c1, smooth, dots), run_time=0.5)

        HB = np.array([0.0, -2.2, 0.0])
        HT = np.array([0.0, 0.9, 0.0])
        left = CubicBezier(HB, np.array([-2.1, -0.7, 0]),
                           np.array([-2.3, 1.7, 0]), HT)
        right = CubicBezier(HT, np.array([2.3, 1.7, 0]),
                            np.array([2.1, -0.7, 0]), HB)
        heart = VGroup(left, right).set_stroke(PINK, 3)
        self.play(Create(left), Create(right), run_time=1.6)
        self.play(heart.animate.set_fill(PINK, opacity=0.75), run_time=0.8)
        c2 = cap("left cubic + right cubic",
                 "两段三次贝塞尔收在同一个尖角，就是爱心")
        self.play(FadeIn(c2), run_time=0.4)
        self.wait(2.4)
