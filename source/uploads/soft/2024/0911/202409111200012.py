# -*- coding: utf-8 -*-
"""德卡斯特里奥：三层线性插值，最后那个黄点的轨迹就是贝塞尔曲线。"""
import numpy as np
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class Casteljau(Scene):
    def construct(self):
        title = cn("德卡斯特里奥作图：黄点轨迹就是曲线", 26)
        self.play(FadeIn(title.to_edge(UP, buff=0.26)), run_time=0.5)
        P0 = np.array([-3.6, -1.7, 0.0])
        P1 = np.array([-1.5, 1.9, 0.0])
        P2 = np.array([1.3, -1.9, 0.0])
        P3 = np.array([3.6, 1.1, 0.0])
        t = ValueTracker(0.0)

        def md(a, b):
            return a + (b - a) * t.get_value()

        def lv():
            a = md(P0, P1)
            b = md(P1, P2)
            c = md(P2, P3)
            d = md(a, b)
            e = md(b, c)
            return a, b, c, d, e, md(d, e)

        def seg(i, j, col, w=2):
            return always_redraw(lambda: Line(lv()[i], lv()[j], stroke_width=w,
                                             stroke_color=col))

        def pt(i, col, r=0.075):
            return always_redraw(lambda: Dot(lv()[i], color=col, radius=r))

        poly = VGroup(
            Line(P0, P1, stroke_width=2, stroke_color=GREY_B),
            Line(P1, P2, stroke_width=2, stroke_color=GREY_B),
            Line(P2, P3, stroke_width=2, stroke_color=GREY_B),
        )
        fixed = VGroup(*[Dot(p, color=WHITE, radius=0.085)
                         for p in (P0, P1, P2, P3)])
        tags = VGroup(*[mono("P%d" % i, 17, WHITE).next_to(
            p, UP if i in (1, 3) else DOWN, buff=0.12)
            for i, p in enumerate((P0, P1, P2, P3))])
        self.play(FadeIn(poly, fixed, tags), run_time=0.9)
        lvl2 = VGroup(seg(0, 1, BLUE), seg(1, 2, BLUE))
        blue = VGroup(pt(0, BLUE_B), pt(1, BLUE_B), pt(2, BLUE_B))
        red = VGroup(seg(3, 4, RED), pt(3, RED_B), pt(4, RED_B))
        yellow = pt(5, YELLOW, 0.095)
        trace = TracedPath(lambda: lv()[5], stroke_width=4,
                           stroke_color=YELLOW)
        self.play(FadeIn(blue), run_time=0.5)
        self.play(FadeIn(lvl2), run_time=0.5)
        self.play(FadeIn(red), run_time=0.5)
        self.add(trace, yellow)
        c0 = cap("3 blue -> 2 red -> 1 yellow", "每一层都是同比例 t 的线性插值")
        self.play(FadeIn(c0), run_time=0.4)
        self.wait(1.2)
        self.play(t.animate.set_value(1.0), run_time=7.0, rate_func=linear)
        self.wait(0.4)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("t goes 0 -> 1", "黄点扫过的轨迹，正是三次贝塞尔曲线", TEAL_C)
        self.play(FadeIn(c1), run_time=0.4)
        self.wait(2.2)
