# -*- coding: utf-8 -*-
"""支3：TracedPath 自动画轨迹；签名 stroke_color，不是 color。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class TracePath(Scene):
    def construct(self):
        title = cn("TracedPath：自动留下运动轨迹", 26).to_edge(UP, buff=0.26)
        circle = Circle(radius=1.7, color=BLUE_C).shift(LEFT * 2)
        self.play(FadeIn(title), run_time=0.5)
        self.play(Create(circle), run_time=1.1)

        dot = Dot(circle.get_start(), color=YELLOW_C, radius=0.11)
        # 真实签名是 stroke_color；color 只是 kwargs 兜底
        trace = TracedPath(dot.get_center, stroke_color=ORANGE,
                           stroke_width=4)
        self.play(FadeIn(dot), run_time=0.4)
        self.add(trace)
        c0 = cap("TracedPath(dot.get_center)",
                 "传入的是取点函数，不是对象本身", YELLOW_C)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.0)
        self.play(MoveAlongPath(dot, circle), run_time=2.4,
                  rate_func=linear)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("stroke_color=ORANGE",
                 "签名是 stroke_color；dissipating_time 可让轨迹消散", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.6)
