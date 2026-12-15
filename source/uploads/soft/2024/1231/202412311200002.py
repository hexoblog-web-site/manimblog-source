# -*- coding: utf-8 -*-
"""use_smoothing 只控制贝塞尔平滑，不改采样点数。"""
import os
os.environ["PATH"] = os.pathsep.join([
    "D:/manim-tools/TinyTeX/TinyTeX/bin/windows", os.environ.get("PATH", "")])
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class SmoothingEffect(Scene):
    def construct(self):
        title = cn("use_smoothing：平滑还是折线", 26).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        # 左：默认平滑
        ax1 = Axes(x_range=[-2, 2, 1], y_range=[0, 2, 1],
                   x_length=4.4, y_length=2.6,
                   axis_config={"include_numbers": False,
                                "stroke_width": 2}).shift(
            LEFT * 3.4 + UP * 0.55)
        g1 = ax1.plot(lambda x: abs(x), x_range=[-2, 2, 0.5],
                      color=BLUE_C, stroke_width=4)
        l1 = mono("use_smoothing=True", 15, BLUE_C).next_to(
            ax1, UP, buff=0.28)
        self.play(Create(ax1), run_time=0.7)
        self.play(FadeIn(l1), run_time=0.3)
        self.play(Create(g1), run_time=1.2)

        # 右：不平滑
        ax2 = Axes(x_range=[-2, 2, 1], y_range=[0, 2, 1],
                   x_length=4.4, y_length=2.6,
                   axis_config={"include_numbers": False,
                                "stroke_width": 2}).shift(
            RIGHT * 3.4 + UP * 0.55)
        g2 = ax2.plot(lambda x: abs(x), x_range=[-2, 2, 0.5],
                      color=ORANGE, stroke_width=4, use_smoothing=False)
        l2 = mono("use_smoothing=False", 15, ORANGE).next_to(
            ax2, UP, buff=0.28)
        self.play(Create(ax2), run_time=0.7)
        self.play(FadeIn(l2), run_time=0.3)
        self.play(Create(g2), run_time=1.2)

        # 底部对比说明
        f1 = mono("both 48 points", 17, YELLOW).shift(DOWN * 1.35)
        f2 = cn("点数完全一样，差的只是 x=0 处的尖点保不保留", 16, GREY_B)
        f2.next_to(f1, DOWN, buff=0.2)
        self.play(FadeIn(f1), run_time=0.5)
        self.play(FadeIn(f2), run_time=0.4)

        c0 = cap("axes.plot(f, use_smoothing=False)",
                 "use_smoothing 不是 plot 的形参，经 kwargs 传给 ParametricFunction",
                 ORANGE)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(2.2)
