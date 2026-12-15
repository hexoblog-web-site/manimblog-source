# -*- coding: utf-8 -*-
"""argmin 的局限：多峰函数只给一个采样极小，不保证是全局最小。"""
from manim import *
import numpy as np


class ArgMinLimitation(Scene):
    def construct(self):
        title = Text("argmin 只给采样点里的最小值", font="STLiti",
                     font_size=28).to_edge(UP, buff=0.35)
        sub = Text("sampled minimum vs global minimum", font="Consolas",
                   font_size=16, color=GREY_B).next_to(title, DOWN, buff=0.12)
        self.add(title, sub)

        ax = Axes(x_range=[-2, 5], y_range=[-3, 6, 1],
                  axis_config={"include_tip": False}).scale(0.85).shift(DOWN * 0.2)
        # 多峰函数：sin(3x) + 0.3x，稀疏采样容易落在浅坑
        func = lambda x: np.sin(3 * x) + 0.3 * x
        graph = ax.plot(func, color=MAROON, x_range=[-2, 5])
        self.add(ax, graph)

        xs = np.linspace(-2, 5, 8)
        yi = func(xs).argmin()
        x_sampled = xs[yi]
        sampled = Dot(ax.c2p(x_sampled, func(x_sampled)), color=RED, radius=0.12)
        self.add(sampled)
        dots = VGroup(*[Dot(ax.c2p(x, func(x)), radius=0.05, color=BLUE)
                        for x in xs])
        self.add(dots)
        def split_label(cn, en, color, size=16):
            a = Text(cn, font="STLiti", font_size=size, color=color)
            b = Text(en, font="Consolas", font_size=size, color=color)
            return VGroup(a, b).arrange(RIGHT, buff=0.12)

        lbl1 = split_label("8 个采样点，argmin 落在", "x≈-1.00", RED
                           ).to_edge(DOWN, buff=0.9).shift(LEFT * 2.6)
        self.add(lbl1)

        note = Text("只采 8 个点，会错过真正的谷底", font="STLiti",
                    font_size=17, color=YELLOW).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(note), run_time=0.3)
        self.play(Indicate(sampled, scale_factor=1.4, run_time=2.4))
        self.wait(0.3)
        note2 = Text("加密到 600 点，才贴近真正的谷底", font="STLiti",
                     font_size=17, color=YELLOW).to_edge(DOWN, buff=0.4)
        self.play(FadeOut(note), FadeOut(lbl1), run_time=0.25)
        self.play(FadeIn(note2), run_time=0.25)
        xs2 = np.linspace(-2, 5, 600)
        x2 = xs2[func(xs2).argmin()]
        self.play(sampled.animate.move_to(ax.c2p(x2, func(x2))), run_time=2.0)
        lbl2 = split_label("此时落在", "x≈-0.56", GREEN
                           ).to_edge(DOWN, buff=0.9).shift(RIGHT * 2.6)
        self.play(FadeIn(lbl2), run_time=0.3)
        self.wait(0.4)
