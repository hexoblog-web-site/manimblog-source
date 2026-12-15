# -*- coding: utf-8 -*-
"""call_updater 参数：挂上时立刻用 dt=0 调一次。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class CallUpdater(Scene):
    def construct(self):
        title = cn("挂载时要不要立刻调一次", 26).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        sq1 = Square(side_length=1.2, color=BLUE_C, fill_opacity=0.3).shift(
            LEFT * 2.6)
        sq2 = Square(side_length=1.2, color=ORANGE, fill_opacity=0.3).shift(
            RIGHT * 2.6)
        self.play(FadeIn(sq1), FadeIn(sq2), run_time=0.7)

        c0 = cap("add_updater(fn)", "只登记，等下一帧才第一次执行", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        sq1.add_updater(lambda m, dt: m.shift(UP * dt))
        self.wait(1.6)
        self.play(FadeOut(c0), run_time=0.3)

        c1 = cap("add_updater(fn, call_updater=True)",
                 "立刻用 dt=0 调一次，再等下一帧", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        sq2.add_updater(lambda m, dt: m.shift(UP * dt), call_updater=True)
        self.wait(1.6)

        c2 = cap("dt = 0",
                 "首帧位移为零，之后与默认写法一样", ORANGE)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(1.4)
