# -*- coding: utf-8 -*-
"""支2：CubicBezier 自定义贝塞尔路径；对比有无 rate_func=linear 的速度。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class BezierPath(Scene):
    def construct(self):
        title = cn("CubicBezier：自定义贝塞尔路径", 26).to_edge(UP, buff=0.26)
        path = CubicBezier(LEFT * 4, LEFT * 2 + UP * 3,
                           RIGHT * 2 + UP * 3, RIGHT * 4)
        path.set_color(BLUE_C).set_stroke(width=3)
        self.play(FadeIn(title), run_time=0.5)
        self.play(Create(path), run_time=1.5)
        c0 = cap("CubicBezier(start, h1, h2, end)",
                 "四个锚点：起点、两个控制柄、终点", YELLOW_C)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.2)

        dot = Dot(path.get_start(), color=YELLOW_C, radius=0.11)
        self.play(FadeIn(dot), run_time=0.4)
        self.play(MoveAlongPath(dot, path), run_time=3.0,
                  rate_func=linear)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("MoveAlongPath(dot, path)",
                 "加 rate_func=linear 才匀速（否则smooth先快后慢）", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.6)
