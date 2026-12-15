# -*- coding: utf-8 -*-
"""函数曲线与坐标轴标签：plot 画图，plot_line_graph 只连离散点。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class PlotAndLabel(Scene):
    def construct(self):
        title = cn("函数曲线与坐标轴标签", 26).to_edge(UP, buff=0.26)
        ax = Axes(x_range=[-5, 5, 1], y_range=[-3, 3, 1],
                  x_length=9, y_length=4.5,
                  axis_config={"include_numbers": True, "font_size": 20})
        ax.shift(DOWN * 0.3)
        xlab = ax.get_x_axis_label(MathTex("x", color=RED),
                                   edge=RIGHT, direction=RIGHT, buff=0.15)
        ylab = ax.get_y_axis_label(MathTex("y", color=BLUE),
                                   edge=UP, direction=UP, buff=0.15)
        graph = ax.plot(lambda x: x ** 2, x_range=[-2, 2], color=GREEN)
        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(ax, xlab, ylab), run_time=1.2)
        self.play(Create(graph), run_time=1.2)
        c0 = cap("ax.plot(lambda x: x**2, x_range=[-2, 2])",
                 "画函数用 plot；plot_line_graph 只连离散点")
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c0), run_time=0.3)
        dot = Dot(ax.c2p(1, 1), color=YELLOW)
        lab = mono("(1, 1)", 18, YELLOW).next_to(dot, UR, buff=0.1)
        self.play(FadeIn(dot, lab), run_time=0.5)
        c1 = cap("ax.c2p(1, 1)",
                 "补上原稿只说没画的：曲线上一点的坐标", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.6)
        self.play(FadeOut(c1), run_time=0.3)
        c2 = cap("get_x_axis_label / get_y_axis_label",
                 "edge 定挂在哪端，direction 定往外偏多少", TEAL_C)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(1.4)
