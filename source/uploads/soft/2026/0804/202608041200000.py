# -*- coding: utf-8 -*-
# 提升层脚本：可独立运行。

from manim import *
import sympy as sp
import numpy as np

class TangentAtPoint(Scene):
    def construct(self):
        x = sp.symbols("x")
        f = x**3 - 2 * x + 1
        df = sp.diff(f, x)
        # 预先编译成数值函数，避免每帧符号运算
        fy = sp.lambdify(x, f, "numpy")
        dfy = sp.lambdify(x, df, "numpy")

        axes = Axes(x_range=[-2.5, 2.5, 1], y_range=[-3, 5, 1],
                    x_length=8, y_length=5).shift(DOWN * 0.3)
        graph = axes.plot(lambda t: fy(t), x_range=[-2.1, 2.1], color=BLUE).set_stroke(width=5)
        self.play(Create(axes), Create(graph), run_time=1.5)

        x0 = ValueTracker(-1.5)
        dot = always_redraw(lambda: Dot(
            axes.c2p(x0.get_value(), fy(x0.get_value())), color=YELLOW, radius=0.12))
        tangent = always_redraw(lambda: self.get_tangent(axes, fy, dfy, x0.get_value()))
        # 固定标注：不放进 always_redraw，避免每帧生成文字文件
        caption = Text("切点沿曲线移动，红线始终是该点切线",
                       font="STLiti", font_size=22, color=GREY_A).to_edge(UP)
        self.add(dot, tangent, caption)

        self.play(x0.animate.set_value(1.5), run_time=5, rate_func=linear)
        self.wait(1.5)

    def get_tangent(self, axes, fy, dfy, xv):
        k = float(dfy(xv))
        y0 = float(fy(xv))
        return Line(axes.c2p(xv - 1, y0 - k), axes.c2p(xv + 1, y0 + k),
                    color=RED).set_stroke(width=4)
