from manim import *

import numpy as np

CN = "STLiti"
MONO = "Consolas"


class PlotShowcase(Scene):
    """综合：坐标轴上绘制 sin 曲线 + 扫光 + 极值标注。"""

    def construct(self):
        ax = Axes(x_range=[-3, 3, 1], y_range=[-1.5, 1.5, 0.5],
                  x_length=10, y_length=5, tips=False)
        curve = ax.plot(lambda x: np.sin(x), x_range=[-3, 3], color=YELLOW)
        self.play(Create(ax), run_time=0.6)
        self.play(Create(curve), run_time=2, rate_func=linear)
        self.play(ShowPassingFlash(curve.copy().set_color(WHITE), run_time=1.5))
        peak = Dot(ax.c2p(np.pi / 2, 1), color=RED, radius=0.08)
        self.play(FadeIn(peak), run_time=0.4)
        self.wait(1.0)
