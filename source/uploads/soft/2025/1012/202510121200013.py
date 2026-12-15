# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> DiscontinuousCurve

from manim import *
import numpy as np


def head(cn, en):
    t = Text(cn, font="STLiti", font_size=30).to_edge(UP, buff=0.38)
    s = Text(en, font="Consolas", font_size=19, color=YELLOW).next_to(t, DOWN, buff=0.12)
    return VGroup(t, s)


class DiscontinuousCurve(Scene):
    def construct(self):
        self.add(head("不连续点：阶跃函数不该被连起来", "ParametricFunction / discontinuities"))

        ax1 = Axes(x_range=[-3, 3, 1], y_range=[-4, 4, 1], x_length=5.6, y_length=4.2,
                   axis_config={"color": GREY_B}).shift(LEFT * 3.2 + DOWN * 0.35)
        ax2 = ax1.copy().shift(RIGHT * 6.4)
        l1 = Text("不写 discontinuities", font="STLiti", font_size=24, color=RED).next_to(ax1, UP, buff=0.18)
        l2 = Text("discontinuities=[0]", font="STLiti", font_size=24, color=GREEN).next_to(ax2, UP, buff=0.18)

        # 阶跃函数：t=0 处跳变，不处理就会被"连"出一条竖直假线
        def branch(ax):
            return lambda t: ax.c2p(t, 1.0 if t > 0 else -1.0)

        raw = ParametricFunction(branch(ax1), t_range=[-3, 3, 0.02], color=RED)
        fixed = ParametricFunction(branch(ax2), t_range=[-3, 3, 0.02], discontinuities=[0], color=GREEN)

        self.play(FadeIn(ax1), FadeIn(ax2), FadeIn(l1), FadeIn(l2), run_time=0.9)
        self.play(Create(raw), Create(fixed), run_time=2.6)

        note = Text("左边多出一条竖直假线，右边在 t=0 处干净断开",
                    font="STLiti", font_size=22, color=YELLOW).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.6)
