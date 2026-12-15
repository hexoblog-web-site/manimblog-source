from manim import *
import numpy as np


def title_block(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=19, color=YELLOW).next_to(t, DOWN, buff=0.12)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font="STLiti", font_size=21, color=YELLOW).to_edge(DOWN, buff=0.42)


class CurveMorph(Scene):
    def construct(self):
        self.add(title_block("曲线变形，坐标系不动", "ax.plot: same x_range keeps sampling aligned"))

        ax = Axes(
            x_range=[-3.4, 3.4, 1],
            y_range=[-2.0, 2.6, 1],
            x_length=8.4,
            y_length=4.5,
            axis_config={"include_tip": True, "stroke_width": 2},
        ).shift(DOWN * 0.4)

        xr = [-2.7, 2.7]
        g1 = ax.plot(lambda x: 0.38 * x ** 2 - 1.4, x_range=xr, color=BLUE, stroke_width=7)
        g2 = ax.plot(lambda x: 1.7 * np.cos(1.15 * x), x_range=xr, color=GREEN, stroke_width=7)

        self.play(Create(ax), run_time=1.0)
        self.play(Create(g1), run_time=0.9)

        f1 = foot("y = 0.38x^2 - 1.4")
        self.play(FadeIn(f1), run_time=0.4)
        self.wait(0.9)

        self.play(Transform(g1, g2, run_time=2.6), FadeOut(f1, run_time=0.3))

        f2 = foot("同一个 Axes，曲线自己走：y = 1.7cos(1.15x)")
        self.play(FadeIn(f2), run_time=0.45)
        self.wait(1.5)
