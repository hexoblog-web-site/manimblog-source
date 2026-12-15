from manim import *
import numpy as np

CN = "STLiti"
MONO = "Consolas"
BG = "#0d1018"
COLORS = [BLUE, TEAL, YELLOW]


def cycloid_of(r):
    """半径 r 的摆线：x=r(t-sin t), y=r(1-cos t)。"""
    def f(t):
        return np.array([r * (t - np.sin(t)), r * (1 - np.cos(t)), 0])
    return f


class CycloidFamily(Scene):
    def construct(self):
        self.camera.background_color = BG
        title = Text("一个函数接口，三种半径的摆线", font=CN, font_size=26).to_edge(UP)
        self.add(title)

        # 同一个 ParametricFunction 接口，只换 r，就得到一族摆线
        curves = VGroup()
        for r, color in zip([0.5, 0.7, 0.9], COLORS):
            c = ParametricFunction(cycloid_of(r), t_range=[0, 2 * PI], color=color)
            c.shift(DOWN * 1.6)
            curves.add(c)

        self.play(LaggedStart(*[Create(c) for c in curves], lag_ratio=0.3),
                  run_time=3)
        self.wait(0.5)

        # r 越大，拱高和跨度都按比例放大——这正是参数方程的缩放语义
        for r, color in zip([0.5, 0.7, 0.9], COLORS):
            lab = Text("r=%.1f" % r, font=MONO, font_size=20, color=color)
            curve = [c for c in curves if c.get_color() == color][0]
            lab.next_to(curve.get_top(), UP, buff=0.15)
            self.play(FadeIn(lab), run_time=0.3)
        self.wait(1.5)

        note = Text("改 r 只改参数方程，绘制逻辑一行不变", font=CN,
                    font_size=20, color=YELLOW).to_edge(DOWN)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(1.2)
