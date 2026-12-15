# -*- coding: utf-8 -*-
"""三种传参：三个点、解包列表、解包数组，Polygon 只包一层。"""
import numpy as np
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


def panel(poly, lab, color, dx):
    """多边形 + 下方中文标签，整体摆到 dx 位置。"""
    tag = cn(lab, 18, color)
    g = VGroup(poly, tag).arrange(DOWN, buff=0.26).shift(UP * 0.3 + RIGHT * dx)
    return poly, tag, g


class VertexArgs(Scene):
    def construct(self):
        title = cn("三种传参，画同一个三角形", 26).to_edge(UP, buff=0.24)
        self.play(FadeIn(title), run_time=0.5)

        p = [[-1.0, -0.85, 0], [1.0, -0.85, 0], [0.0, 1.0, 0]]
        arr = np.array(p)
        t1 = Polygon(p[0], p[1], p[2]).scale(0.9)
        t2 = Polygon(*p).scale(0.9)
        t3 = Polygon(*arr).scale(0.9)
        t1, l1, g1 = panel(t1, "传三个点", GREEN, -4.2)
        t2, l2, g2 = panel(t2, "解包列表", TEAL, 0.0)
        t3, l3, g3 = panel(t3, "解包数组", BLUE, 4.2)

        c0 = cap("Polygon(p1, p2, p3)", "三个点当三个位置参数，最直观")
        self.play(FadeIn(c0), run_time=0.4)
        self.play(Create(t1), FadeIn(l1), run_time=1.2)
        self.wait(0.9)

        c1 = cap("Polygon(*points)", "列表前加星号，等同于逐个传点")
        self.play(ReplacementTransform(c0, c1), run_time=0.4)
        self.play(Create(t2), FadeIn(l2), run_time=1.2)
        self.wait(0.9)

        c2 = cap("Polygon(*arr)", "numpy 数组按行解包，结果一模一样")
        self.play(ReplacementTransform(c1, c2), run_time=0.4)
        self.play(Create(t3), FadeIn(l3), run_time=1.2)
        self.wait(1.2)

        c3 = cap("Polygon(points)   # missing *",
                 "整体只包一层，直接抛 ValueError", RED_C)
        self.play(ReplacementTransform(c2, c3), run_time=0.5)
        self.play(Indicate(t2, color=RED, scale_factor=1.15), run_time=1.3)
        self.wait(1.4)
