# -*- coding: utf-8 -*-
"""一个拐角涨四个点：add_points_as_corners 的点数实测。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class CornerPoints(Scene):
    def construct(self):
        title = cn("轨迹上的点，其实是贝塞尔控制点", 26).to_edge(UP, buff=0.26)
        xs = [-3.0, -1.0, 1.0, 3.0]
        path = VMobject(color=ORANGE, stroke_width=3)
        start = LEFT * 3.0 + DOWN * 0.6
        path.set_points_as_corners([start, start])
        self.play(FadeIn(title), run_time=0.6)

        nums = []
        for i, x in enumerate(xs[1:], 1):
            y = 0.9 * np.sin(i * 1.1)
            path.add_points_as_corners([np.array([x, y, 0]) + DOWN * 0.6])
            dot = Dot(np.array([x, y, 0]) + DOWN * 0.6, color=YELLOW, radius=0.09)
            lab = mono("%d -> %d" % (i, len(path.points)), 18, ORANGE)
            lab.move_to(np.array([x, y, 0]) + UP * 1.0 + DOWN * 0.6)
            nums.append(VGroup(dot, lab))
            self.play(Create(path), FadeIn(dot), FadeIn(lab), run_time=0.7)

        # 放大一段，画锚点与控制点
        zoom = VGroup()
        a = np.array([1.0, 0.9 * np.sin(2.2), 0]) + DOWN * 0.6
        b = np.array([3.0, 0.9 * np.sin(3.3), 0]) + DOWN * 0.6
        for k, t in enumerate((1 / 3, 2 / 3)):
            h = a + (b - a) * t
            zoom.add(Dot(h, color=TEAL, radius=0.06))
        zoom.add(Dot(a, color=WHITE, radius=0.07))
        zoom.add(Dot(b, color=WHITE, radius=0.07))
        self.play(FadeIn(zoom), run_time=0.6)

        c0 = cap("nppcc = 4, one corner adds 4 points",
                 "锚点、两个手柄、终点，四个点存一段直线", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c0), FadeOut(title), run_time=0.5)
