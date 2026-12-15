# -*- coding: utf-8 -*-
# 177 例二：二次函数的顶点与零点（ax.c2p 标点）
# 渲染：manim -qh -r 1920,1080 --fps 60 <本文件> QuadraticMarker

from manim import *
import numpy as np


def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)


class QuadraticMarker(Scene):
    def construct(self):
        self.add(head("二次函数：把顶点和零点标出来", "Axes.plot / ax.c2p"))

        def f(x):
            return 0.5 * x ** 2 - 2 * x + 1

        ax = Axes(x_range=[-0.5, 5, 1], y_range=[-2, 4, 1],
                  x_length=7.6, y_length=4.6,
                  axis_config={"color": GREY_B, "include_numbers": True, "font_size": 18})
        ax.shift(DOWN * 0.25)
        graph = ax.plot(f, x_range=[-0.2, 4.6], color=GREEN, stroke_width=5)

        # 顶点 (2, -1)：f'(x)=x-2=0
        vx, vy = 2.0, f(2.0)
        vertex = Dot(ax.c2p(vx, vy), color=YELLOW, radius=0.07)
        v_lab = MathTex(r"(2,\,-1)", color=YELLOW).scale(0.62)
        v_lab.next_to(vertex, DOWN, buff=0.2)

        # 零点 2±√2，用 ax.c2p 逐个落点
        roots = [2 - np.sqrt(2), 2 + np.sqrt(2)]
        r_dots = VGroup(*[Dot(ax.c2p(x, 0), color=ORANGE, radius=0.06) for x in roots])
        r_lab = MathTex(r"x=2\pm\sqrt{2}", color=ORANGE).scale(0.6)
        r_lab.next_to(ax.c2p(roots[1], 0), DOWN, buff=0.5)

        form = MathTex(r"y=\tfrac{1}{2}x^2-2x+1", color=GREEN).scale(0.72).to_corner(UR)

        self.play(Create(ax), run_time=1.1)
        self.play(Create(graph), run_time=2.0)
        self.play(FadeIn(form), run_time=0.4)
        self.play(FadeIn(VGroup(vertex, v_lab)), run_time=0.6)
        self.play(FadeIn(VGroup(r_dots, r_lab)), run_time=0.6)
        self.play(FadeIn(foot("算好的关键点，用 ax.c2p 换成屏幕坐标再画")), run_time=0.5)
        self.wait(1.8)
