# -*- coding: utf-8 -*-
"""颜色渐变与 show_signed_area：多个颜色生成渐变，负面积反色。"""
from manim import *


class AreaGradient(Scene):
    def construct(self):
        title = Text("颜色渐变与负面积提示", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        ax = Axes(x_range=[-2, 2], y_range=[-2, 2], tips=False,
                  x_length=8, y_length=4.6).shift(DOWN * 0.4)
        curve = ax.plot(lambda x: x ** 2 - 1, x_range=[-1.6, 1.6],
                        color=BLUE)
        rects = ax.get_riemann_rectangles(
            curve, x_range=[-1.6, 1.6], dx=0.2,
            color=(TEAL, BLUE, PURPLE), fill_opacity=0.7,
            show_signed_area=True,
        )
        self.add(title, ax, curve)

        note = Text("传入颜色元组会生成渐变；曲线在轴下方时自动反色",
                    font="STLiti", font_size=18, color=YELLOW)
        note.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.4)
        self.play(FadeIn(rects), run_time=1.6)
        self.wait(0.6)
