# -*- coding: utf-8 -*-
"""顶点顺序：同样四个点，换个次序就成了自交图形。"""
import numpy as np
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


A = [-1.9, -1.0, 0]
B = [1.9, -1.0, 0]
C = [1.9, 1.1, 0]
D = [-1.9, 1.1, 0]


def numbered(poly, dx, color):
    """多边形 + 每个顶点向外侧标序号。"""
    poly.shift(RIGHT * dx + UP * 0.32)
    g = VGroup(poly)
    cen = poly.get_center()
    for k, v in enumerate(poly.get_vertices()):
        dot = Dot(v, radius=0.075, color=color)
        out = np.array([v[0] - cen[0], v[1] - cen[1], 0])
        out = out / (np.linalg.norm(out) + 1e-6) * 0.36
        num = mono(str(k + 1), 20, color).move_to(v + out)
        g.add(dot, num)
    g.remove(poly)
    return poly, g


class OrderMatters(Scene):
    def construct(self):
        title = cn("点的顺序，就是连边的顺序", 26).to_edge(UP, buff=0.22)
        self.play(FadeIn(title), run_time=0.5)

        good = Polygon(A, B, C, D, color=GREEN, fill_opacity=0.18)
        good, m1 = numbered(good, -3.35, GREEN)
        lab1 = cn("按 1-2-3-4 传", 19, GREEN).next_to(good, DOWN, buff=0.66)

        c0 = cap("Polygon(a, b, c, d)", "按参数顺序依次连边，末点自动接回首点")
        self.play(FadeIn(c0), run_time=0.4)
        self.play(Create(good), FadeIn(m1), run_time=1.4)
        self.play(FadeIn(lab1), run_time=0.4)
        self.wait(1.3)

        bad = Polygon(A, C, B, D, color=RED, fill_opacity=0.18)
        bad, m2 = numbered(bad, 3.35, RED)
        lab2 = cn("按 1-3-2-4 传", 19, RED).next_to(bad, DOWN, buff=0.66)
        c1 = cap("多边形不会替你重排顶点", "次序一换，边互相穿过，形状就变了",
                 RED_C)
        self.play(ReplacementTransform(c0, c1), run_time=0.4)
        self.play(Create(bad), FadeIn(m2), run_time=1.6)
        self.play(FadeIn(lab2), run_time=0.4)
        self.wait(1.3)

        c2 = cap("poly.get_vertices()", "返回的点序，和你传进去的顺序完全一致")
        self.play(ReplacementTransform(c1, c2), run_time=0.4)
        self.play(Indicate(bad, color=RED, scale_factor=1.12), run_time=1.3)
        self.wait(1.6)
