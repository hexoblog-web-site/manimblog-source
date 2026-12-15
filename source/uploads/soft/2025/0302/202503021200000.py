# -*- coding: utf-8 -*-
"""手搓轨迹：每帧把新点接到路径末尾。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ManualTrace(Scene):
    def construct(self):
        title = cn("最朴素的做法：每帧接一个点", 26).to_edge(UP, buff=0.26)
        pivot = Dot(RIGHT * 2.4, color=GREY_B, radius=0.07)
        dot = Dot(LEFT * 0.6, color=YELLOW, radius=0.11)
        path = VMobject(color=ORANGE, stroke_width=3)
        path.set_points_as_corners([dot.get_center()] * 2)

        def update_path(m):
            prev = m.copy()
            prev.add_points_as_corners([dot.get_center()])
            m.become(prev)

        path.add_updater(update_path)
        self.add(path, pivot, dot)
        self.play(FadeIn(title), run_time=0.6)

        self.play(Rotating(dot, angle=PI, about_point=pivot.get_center(),
                           run_time=3.0, rate_func=linear))
        self.play(dot.animate.shift(UP * 1.6), run_time=1.2)
        self.play(dot.animate.shift(LEFT * 2.4), run_time=1.2)
        self.wait(0.5)
        c0 = cap("path.add_updater(update_path)",
                 "路径每帧自己更新，不用在动画里手动托管", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c0), FadeOut(title), run_time=0.5)
