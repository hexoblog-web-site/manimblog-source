# -*- coding: utf-8 -*-
"""get_graph_label 贴标签，c2p 把数学坐标换成屏幕坐标取点。"""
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


class LabelAndPoint(Scene):
    def construct(self):
        title = cn("贴标签与取点：label + c2p", 26).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        axes = Axes(x_range=[-1, 4, 1], y_range=[0, 8, 2],
                    x_length=6.4, y_length=3.8,
                    axis_config={"include_numbers": True,
                                 "font_size": 18, "stroke_width": 2})
        axes.shift(LEFT * 1.6 + DOWN * 0.1)
        self.play(Create(axes), run_time=1.0)

        graph = axes.plot(lambda x: x ** 2, x_range=[0, 2.6, 0.05],
                          color=BLUE_C, stroke_width=4)
        self.play(Create(graph), run_time=1.4)

        # get_graph_label 带 dot
        lab = axes.get_graph_label(graph, label="x^2", x_val=2,
                                   direction=UP + RIGHT, dot=True,
                                   color=TEAL_C)
        self.play(FadeIn(lab), run_time=0.7)

        # c2p 取点
        p = axes.c2p(2, 4)
        dot = Dot(p, color=YELLOW, radius=0.08)
        line1 = DashedLine(axes.c2p(2, 0), p, color=GREY_B,
                           stroke_width=1.6, dash_length=0.1)
        line2 = DashedLine(axes.c2p(0, 4), p, color=GREY_B,
                           stroke_width=1.6, dash_length=0.1)
        self.play(Create(line1), Create(line2), run_time=0.7)
        self.play(FadeIn(dot, scale=0.5), run_time=0.4)

        # 右侧说明
        info = VGroup(
            mono("axes.c2p(2, 4)", 16, YELLOW),
            cn("数学坐标 -> 屏幕坐标", 15, GREY_B),
            mono("-> [%.1f, %.1f, 0.0]" % (p[0], p[1]), 15, YELLOW),
            mono("get_graph_label(..., dot=True)", 14, TEAL_C),
            cn("label 可以是字符串或 VMobject", 15, GREY_B),
        ).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
        info.shift(RIGHT * 4.1 + UP * 0.9)
        box = SurroundingRectangle(info, buff=0.26, color=TEAL_C,
                                   stroke_width=2)
        self.play(Create(box), run_time=0.5)
        self.play(FadeIn(info), run_time=0.8)

        c0 = cap("axes.c2p(x, y) / axes.p2c(point)",
                 "c2p 换成屏幕坐标才能放 Dot，p2c 反过来还原数学坐标", TEAL_C)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(2.2)
