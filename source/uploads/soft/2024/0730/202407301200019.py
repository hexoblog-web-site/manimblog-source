# -*- coding: utf-8 -*-
"""支4：ParametricFunction 参数曲线 + MoveAlongPath；t_range 三个数才是步长。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ParamPath(Scene):
    def construct(self):
        title = cn("ParametricFunction：公式定义路径", 26).to_edge(
            UP, buff=0.26)

        def curve(t):
            return np.array([3.2 * np.sin(t),
                             1.6 * np.sin(2 * t), 0])

        path = ParametricFunction(curve, t_range=[0, TAU, 0.01],
                                  color=BLUE_C, stroke_width=3)
        self.play(FadeIn(title), run_time=0.5)
        self.play(Create(path), run_time=1.8)
        c0 = cap("t_range=[0, TAU, 0.01]",
                 "三元组第三位是步长；只写两位默认步长 1", YELLOW_C)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.2)

        dot = Dot(path.point_from_proportion(0), color=YELLOW_C, radius=0.11)
        self.play(FadeIn(dot), run_time=0.4)
        self.play(MoveAlongPath(dot, path), run_time=3.0,
                  rate_func=linear)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("MoveAlongPath(dot, path)",
                 "参数曲线也是 VMobject，可直接当路径", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.6)
