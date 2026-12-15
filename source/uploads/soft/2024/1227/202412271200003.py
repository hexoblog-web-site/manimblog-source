# -*- coding: utf-8 -*-
"""坐标系里沿函数曲线走：c2p 把数学坐标换成屏幕坐标。"""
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


class InAxes(Scene):
    def construct(self):
        title = cn("四、坐标系里沿曲线走", 25).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        axes = Axes(x_range=[0, 4, 1], y_range=[0, 8, 2],
                    x_length=7.0, y_length=3.6,
                    axis_config={"include_numbers": True,
                                 "font_size": 18, "stroke_width": 2})
        axes.shift(LEFT * 1.2 + DOWN * 0.25)
        self.play(Create(axes), run_time=0.9)

        graph = axes.plot(lambda x: x ** 2, x_range=[0, 2.8, 0.05],
                          color=BLUE_C, stroke_width=4)
        self.play(Create(graph), run_time=1.2)

        dot = Dot(graph.points[0], color=YELLOW, radius=0.13)
        self.play(FadeIn(dot, scale=0.5), run_time=0.3)

        # 竖直虚线跟随
        follow = always_redraw(lambda: DashedLine(
            axes.c2p(axes.p2c(dot.get_center())[0], 0),
            dot.get_center(), color=GREY_B, stroke_width=1.6,
            dash_length=0.1))
        self.add(follow)
        self.play(MoveAlongPath(dot, graph), run_time=2.4)

        # 右侧说明
        info = VGroup(
            mono("axes.c2p(x, y)", 16, TEAL_C),
            cn("数学坐标 -> 屏幕坐标", 15, GREY_B),
            mono("p = axes.c2p(1, 1)", 15, TEAL_C),
            cn("点要落在函数上，先算 y 再换坐标", 15, GREY_B),
        ).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        info.shift(RIGHT * 4.3 + UP * 1.0)
        self.play(FadeIn(info), run_time=0.7)

        c0 = cap("MoveAlongPath(dot, graph)",
                 "graph 本身就是 VMobject，可以直接当路径用", BLUE_C)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
