# -*- coding: utf-8 -*-
"""执行顺序是类名字母序，不是定义顺序。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class NameOrder(Scene):
    def construct(self):
        title = cn("顺序取的是类名字母序", 26).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        head_l = cn("源码里这样写", 19, GREY_B).move_to(LEFT * 4.4 + UP * 2.35)
        lines = [("class Zeta(Scene):", PINK), ("class Alpha(Scene):", TEAL),
                 ("class Mike(Scene):", ORANGE)]
        src = VGroup(*[mono(t, 22, c) for t, c in lines]).arrange(
            DOWN, buff=0.42, aligned_edge=LEFT)
        src.next_to(head_l, DOWN, buff=0.32).align_to(head_l, LEFT)
        self.play(FadeIn(head_l), LaggedStart(*[FadeIn(s) for s in src],
                                              lag_ratio=0.2), run_time=1.4)
        self.wait(0.6)

        head_r = cn("实际执行顺序", 19, GREY_B).move_to(RIGHT * 3.2 + UP * 2.35)
        order = [("1. Alpha", TEAL), ("2. Mike", ORANGE), ("3. Zeta", PINK)]
        run = VGroup(*[mono(t, 22, c) for t, c in order]).arrange(
            DOWN, buff=0.42, aligned_edge=LEFT)
        run.next_to(head_r, DOWN, buff=0.32).align_to(head_r, LEFT)
        self.play(FadeIn(head_r), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in run],
                              lag_ratio=0.4), run_time=1.8)
        arrow = Arrow(src.get_right() + RIGHT * 0.2, run.get_left() - RIGHT * 0.2,
                      color=GREY_B, stroke_width=3, buff=0)
        self.play(GrowArrow(arrow), run_time=0.7)
        self.wait(0.6)

        c = cap("inspect.getmembers(module)", "按成员名排序，所以 Alpha 抢在 Mike 前面")
        self.play(FadeIn(c), run_time=0.4)
        self.wait(2.0)
