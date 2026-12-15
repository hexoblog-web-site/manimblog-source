# -*- coding: utf-8 -*-
# 178 新增示例：用隐函数画等势线（两个等量点电荷）
# 渲染：manim -qh -r 1920,1080 --fps 60 <本文件> ImplicitPotential

from manim import *
import numpy as np


def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)


class ImplicitPotential(Scene):
    def construct(self):
        self.add(head("一个类画整族等势线", "ImplicitFunction / equipotential"))
        axes = Axes(x_range=[-4, 4, 1], y_range=[-3, 3, 1], x_length=7.6, y_length=5.2,
                    axis_config={"color": GREY_B})

        def potential(c):
            # 两个等量点电荷在 (±1, 0)，把水平 c 直接减进函数里，F=0 就是该等势线
            return lambda x, y: (1 / np.hypot(x - 1, y)
                                 + 1 / np.hypot(x + 1, y) - c)

        levels = [(2.2, BLUE), (1.3, TEAL), (0.85, GOLD)]
        curves = VGroup(*[
            ImplicitFunction(potential(c), x_range=[-3.8, 3.8], y_range=[-2.8, 2.8],
                             color=col).set_stroke(col, width=4)
            for c, col in levels
        ])
        charges = VGroup(Dot(axes.c2p(-1, 0), color=RED, radius=0.09),
                         Dot(axes.c2p(1, 0), color=RED, radius=0.09))
        lab = MathTex(r"\frac{1}{r_1}+\frac{1}{r_2}=c", color=YELLOW).scale(0.8).to_corner(UR)

        self.add(axes, lab, charges)
        self.play(Create(curves[0]), run_time=1.6)
        self.play(Create(curves[1]), run_time=1.6)
        self.play(Create(curves[2]), run_time=1.6)
        self.play(FadeIn(foot("换个 c 就换一条等势线，同一个类能画整族")), run_time=0.5)
        self.wait(2.0)
