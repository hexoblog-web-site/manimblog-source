# -*- coding: utf-8 -*-
"""dissipating_time 让旧轨迹按时间切片消失。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class DissipateTrace(Scene):
    def construct(self):
        title = cn("让旧轨迹慢慢散掉", 26).to_edge(UP, buff=0.26)
        dot = Dot(LEFT * 4.2, color=YELLOW, radius=0.11)
        trace = TracedPath(dot.get_center, stroke_color=TEAL,
                           stroke_width=3.2, dissipating_time=1.4,
                           stroke_opacity=[0.2, 1])
        self.add(trace, dot)
        self.play(FadeIn(title), run_time=0.6)

        self.play(dot.animate.shift(RIGHT * 3.0), run_time=2.2, rate_func=linear)
        self.play(dot.animate(path_arc=PI / 3).shift(RIGHT * 2.6),
                  run_time=2.0, rate_func=linear)
        self.play(dot.animate(path_arc=-PI / 3).shift(RIGHT * 2.6),
                  run_time=2.0, rate_func=linear)
        self.wait(0.5)
        c0 = cap("dissipating_time=1.4",
                 "按 dt 累加时间，超出窗口就从开头切段", TEAL)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("stroke_opacity=[0, 1]",
                 "透明度沿轨迹两端渐变，尾巴自然淡出", YELLOW)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c1), FadeOut(title), run_time=0.5)
