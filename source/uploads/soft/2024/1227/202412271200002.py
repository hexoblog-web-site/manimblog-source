# -*- coding: utf-8 -*-
"""TracedPath：每帧取一次位置，连成轨迹。"""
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


class TracePath(Scene):
    def construct(self):
        title = cn("三、TracedPath 记录轨迹", 25).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        orbit = Circle(radius=2.0, color=GREY_D, stroke_width=2)
        orbit.set_stroke(opacity=0.5)
        self.play(Create(orbit), run_time=0.7)

        hub = Dot(ORIGIN, color=BLUE_C, radius=0.06)
        dot = Dot(orbit.point_at_angle(0), color=YELLOW, radius=0.14)
        trace = TracedPath(dot.get_center, stroke_color=RED,
                           stroke_width=4)
        self.add(trace)
        self.play(FadeIn(hub), run_time=0.3)

        self.play(Rotating(dot, about_point=ORIGIN, angle=TAU,
                           run_time=3.2, rate_func=linear))

        c0 = cap("TracedPath(dot.get_center)",
                 "传函数对象而不是调用结果，它每帧自己取一次位置", RED)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.6)
