# -*- coding: utf-8 -*-
# 177 例四：参数一动，曲线跟着走（ValueTracker + always_redraw）
# 渲染：manim -qh -r 1920,1080 --fps 60 <本文件> PhaseShift

from manim import *
import numpy as np


def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)


class PhaseShift(Scene):
    def construct(self):
        self.add(head("参数一动，曲线跟着走", "ValueTracker / always_redraw"))
        ax = Axes(x_range=[-1, 7.5, 1], y_range=[-1.8, 1.8, 1],
                  x_length=9.2, y_length=3.9,
                  axis_config={"color": GREY_B, "include_numbers": True, "font_size": 18})
        ax.shift(DOWN * 0.25)

        phase = ValueTracker(0.0)
        wave = always_redraw(lambda: ax.plot(
            lambda x: np.sin(x - phase.get_value()),
            x_range=[-0.8, 7.2], color=TEAL, stroke_width=5))
        ghost = ax.plot(np.sin, x_range=[-0.8, 7.2], color=GREY_D, stroke_width=2)
        lab = MathTex(r"y=\sin(x-\varphi)", color=TEAL).scale(0.75).to_corner(UR)
        phi = always_redraw(lambda: DecimalNumber(phase.get_value(), num_decimal_places=2)
                            .scale(0.55).set_color(YELLOW).next_to(lab, DOWN, buff=0.2))

        self.play(Create(ax), run_time=1.1)
        self.add(ghost)
        self.play(FadeIn(wave), FadeIn(lab), run_time=0.6)
        self.add(phi)
        self.play(phase.animate.set_value(TAU), run_time=4.2, rate_func=linear)
        self.play(FadeIn(foot("相位转到 2π，波形整体右移一个周期，与原曲线重合")), run_time=0.5)
        self.wait(1.8)
