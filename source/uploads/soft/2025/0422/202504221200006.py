# -*- coding: utf-8 -*-
"""采样密度决定 argmin 精度：20 点 vs 200 点，采样点逐个落在曲线上。"""
from manim import *
import numpy as np


def split_label(cn, en, color, size=16):
    a = Text(cn, font="STLiti", font_size=size, color=color)
    b = Text(en, font="Consolas", font_size=size, color=color)
    return VGroup(a, b).arrange(RIGHT, buff=0.1)


class ArgMinSampling(Scene):
    def construct(self):
        title = Text("采样越密，argmin 越贴近谷底", font="STLiti",
                     font_size=28).to_edge(UP, buff=0.32)
        sub = Text("f(x) = 2(x-5)^2  sampled at 20 / 200 points",
                   font="Consolas", font_size=15, color=GREY_B
                   ).next_to(title, DOWN, buff=0.1)
        self.add(title, sub)

        ax = Axes(x_range=[0, 10], y_range=[0, 100, 20],
                  axis_config={"include_tip": False, "include_ticks": False}
                  ).scale(0.7).shift(DOWN * 0.45)
        func = lambda x: 2 * (x - 5) ** 2
        graph = ax.plot(func, color=MAROON, x_range=[0, 10])
        x_lbl = Text("x", font="Consolas", font_size=20).next_to(
            ax.x_axis.get_end(), DOWN, buff=0.15)
        self.add(ax, graph, x_lbl)

        def grid(n, color, radius=0.05):
            xs = np.linspace(0, 10, n)
            return xs, VGroup(*[Dot(ax.c2p(x, func(x)), radius=radius,
                                    color=color) for x in xs])

        cap = Text("20 个采样点", font="STLiti", font_size=18,
                   color=BLUE).to_edge(DOWN, buff=0.3)
        self.add(cap)

        xs20, grid20 = grid(20, BLUE, 0.07)
        self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in grid20],
                              lag_ratio=0.12, run_time=2.4))
        x20 = xs20[func(xs20).argmin()]
        mark1 = Dot(ax.c2p(x20, func(x20)), color=RED, radius=0.14)
        drop1 = DashedLine(ax.c2p(x20, 0), ax.c2p(x20, func(x20)),
                           color=RED, stroke_width=1.4)
        lab1 = Text("x=5.263", font="Consolas", font_size=16, color=RED
                    ).next_to(drop1, DOWN, buff=0.12)
        self.play(FadeIn(mark1, scale=1.4), Create(drop1), run_time=1.0)
        self.play(FadeIn(lab1, shift=UP * 0.15), run_time=0.5)
        self.wait(0.5)

        cap2 = Text("200 个采样点", font="STLiti", font_size=18,
                    color=TEAL).to_edge(DOWN, buff=0.3)
        self.play(FadeOut(cap), run_time=0.25)
        self.play(FadeIn(cap2), run_time=0.25)
        self.play(FadeOut(VGroup(grid20, mark1, drop1, lab1)), run_time=0.5)

        xs200, grid200 = grid(200, TEAL, 0.045)
        self.play(LaggedStart(*[FadeIn(d, scale=0.6) for d in grid200],
                              lag_ratio=0.02, run_time=2.2))
        x200 = xs200[func(xs200).argmin()]
        mark2 = Dot(ax.c2p(x200, func(x200)), color=GREEN, radius=0.14)
        drop2 = DashedLine(ax.c2p(x200, 0), ax.c2p(x200, func(x200)),
                           color=GREEN, stroke_width=1.4)
        lab2 = Text("x=4.975", font="Consolas", font_size=16, color=GREEN
                    ).next_to(drop2, DOWN, buff=0.12)
        self.play(FadeIn(mark2, scale=1.4), Create(drop2), run_time=1.0)
        self.play(FadeIn(lab2, shift=UP * 0.15), run_time=0.5)

        tip = Text("误差从 0.263 缩到 0.025，argmin 只看采样点",
                   font="STLiti", font_size=16, color=YELLOW
                   ).to_edge(DOWN, buff=0.85)
        self.play(FadeIn(tip), run_time=0.5)
        self.wait(0.8)
