# -*- coding: utf-8 -*-
"""remove_updater 按函数对象身份匹配，lambda 要留引用才能摘。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class RemoveUpdater(Scene):
    def construct(self):
        title = cn("摘 updater：要传回同一个函数", 26).to_edge(
            UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        dot = Dot(LEFT * 3.5, color=YELLOW, radius=0.13)
        badge = VGroup(
            cn("挂了 1 个 updater", 17, YELLOW),
            cn("摘不掉就一直动", 16, GREY_B),
        ).arrange(DOWN, buff=0.1, aligned_edge=LEFT).move_to(
            RIGHT * 2.6 + UP * 0.8)
        self.play(FadeIn(dot), FadeIn(badge), run_time=0.8)

        def drift(mob, dt):
            mob.shift(RIGHT * dt * 1.2)

        dot.add_updater(drift)
        c0 = cap("add_updater(drift)", "函数对象存在变量里", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c0), run_time=0.3)

        dot.remove_updater(drift)
        self.play(dot.animate.set_color(TEAL_C), run_time=0.4)
        c1 = cap("remove_updater(drift)",
                 "同一个对象传回去，成功摘除并停住", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.8)
