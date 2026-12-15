# -*- coding: utf-8 -*-
import os

os.environ["PATH"] = ("D:/manim-tools/TinyTeX/TinyTeX/bin/windows"
                      + os.pathsep + os.environ.get("PATH", ""))

from manim import *  # noqa: E402


def mix(code, cn, size=22, c1=YELLOW, c2=GREY_B):
    """ASCII 用 Consolas、中文用 STLiti，同基线排列。"""
    b = Text(cn, font="STLiti", font_size=size, color=c2)
    if not code:
        return b
    a = Text(code, font="Consolas", font_size=size, color=c1)
    return VGroup(a, b).arrange(RIGHT, buff=0.18, aligned_edge=DOWN)


class NumberPlaneCurves(Scene):
    """plot_parametric_curve 返回 ParametricFunction，必须 Create 才上屏。"""

    def construct(self):
        title = Text("在坐标平面上绘制函数图像", font="STLiti", font_size=34)
        title.to_edge(UP, buff=0.45)
        plane = NumberPlane(x_range=[-4, 4, 1], y_range=[-16, 16, 4],
                            x_length=6, y_length=6)
        parabola = plane.plot_parametric_curve(
            lambda x: [x, x ** 2], t_range=[-3.5, 3.5, 0.01],
            color=YELLOW, stroke_width=4)
        cubic = plane.plot_parametric_curve(
            lambda x: [x, x ** 3], t_range=[-2.5, 2.5, 0.01],
            color=RED, stroke_width=4)
        legend = VGroup(
            mix("y = x^2", "抛物线", 20, YELLOW),
            mix("y = x^3", "三次曲线", 20, RED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14).to_corner(DL, buff=0.4)
        self.play(FadeIn(title), run_time=0.6)
        self.play(FadeIn(plane), run_time=1.0)
        self.play(LaggedStart(Create(parabola), Create(cubic),
                              lag_ratio=0.5, run_time=2.4))
        self.play(FadeIn(legend), run_time=0.8)
        pts = mix("%d pts" % parabola.get_num_points(), "采样点数", 20, TEAL)
        pts.to_corner(DR, buff=0.45)
        self.play(FadeIn(pts), run_time=0.6)
        self.wait(2.6)
