# -*- coding: utf-8 -*-
# 177 例三：tan 的不连续点，不写 discontinuities 会连出竖直假线
# 渲染：manim -qh -r 1920,1080 --fps 60 <本文件> TanDiscontinuity

from manim import *
import numpy as np


def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)


def tan_clipped(x):
    """tan 在渐近线附近趋于无穷，截断一下免得曲线飞出画面"""
    return np.clip(np.tan(x), -4.5, 4.5)


class TanDiscontinuity(Scene):
    def construct(self):
        self.add(head("不连续点：别让它连出竖直假线", "FunctionGraph / discontinuities"))

        def make_axes(x_shift):
            return Axes(x_range=[-4.4, 4.4, 1], y_range=[-4, 4, 1],
                        x_length=4.5, y_length=3.5,
                        axis_config={"color": GREY_B}).shift(x_shift + DOWN * 0.45)

        ax_l = make_axes(LEFT * 3.4)
        ax_r = make_axes(RIGHT * 3.4)

        raw = ax_l.plot(tan_clipped, x_range=[-4.2, 4.2], color=RED, stroke_width=4,
                        use_smoothing=False)
        asy = [-3 * PI / 2, -PI / 2, PI / 2, 3 * PI / 2]
        fixed = ax_r.plot(tan_clipped, x_range=[-4.2, 4.2], color=GREEN, stroke_width=4,
                          discontinuities=asy, use_smoothing=False)

        l_lab = Text("不写 discontinuities", font_size=19, color=RED).next_to(ax_l, DOWN, buff=0.18)
        r_lab = Text("discontinuities 给出断点", font_size=19, color=GREEN).next_to(ax_r, DOWN, buff=0.18)

        self.play(Create(ax_l), Create(ax_r), run_time=1.2)
        self.play(Create(raw), run_time=2.2)
        self.play(FadeIn(l_lab), run_time=0.4)
        self.play(Create(fixed), run_time=2.2)
        self.play(FadeIn(r_lab), run_time=0.4)
        self.play(FadeIn(foot("渐近线处函数无定义，不声明断点就会被硬连起来")), run_time=0.5)
        self.wait(1.8)
