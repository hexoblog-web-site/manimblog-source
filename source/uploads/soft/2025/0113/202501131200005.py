# -*- coding: utf-8 -*-
"""平行线的 RightAngle 是空对象：源码里捕获不相交异常后直接 return。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ParallelNoAngle(Scene):
    def construct(self):
        title = cn("平行线没有直角标记", 26).to_edge(UP, buff=0.26)
        l1 = Line(LEFT * 2 + DOWN, RIGHT * 2 + DOWN, color=BLUE_C)
        l2 = Line(LEFT * 2 + UP, RIGHT * 2 + UP, color=TEAL_C)
        # 两条平行线无交点：RightAngle 变成空 Mobject，画面上什么都没有
        ra = RightAngle(l1, l2, length=0.3, color=YELLOW)
        self.play(FadeIn(title), run_time=0.6)
        self.play(Create(l1), Create(l2), run_time=1.0)

        c0 = cap("RightAngle(l1, l2)  l1 // l2",
                 "两线平行无交点，标记是空对象", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.4)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("len(right_angle.points) = 0",
                 "探针实测点数为 0，源码捕获异常后直接 return", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.8)
