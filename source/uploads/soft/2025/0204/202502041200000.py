# -*- coding: utf-8 -*-
"""updater 每帧按 dt 累加：转起来、摘掉停住，与帧率无关。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class RotateByDt(Scene):
    def construct(self):
        title = cn("按 dt 累加：每帧转一点", 26).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        guide = Circle(radius=1.6, color=GREY_D, stroke_width=1.5)
        origin = Dot(ORIGIN, color=BLUE_C, radius=0.08)
        line = Line(ORIGIN, LEFT * 1.6, color=YELLOW, stroke_width=7)
        self.play(Create(guide), FadeIn(origin), Create(line), run_time=0.9)

        def spin(mob, dt):
            mob.rotate_about_origin(dt)

        line.add_updater(spin)
        c0 = cap("rotate_about_origin(dt)",
                 "dt 是距上一帧的秒数，累加与帧率无关", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(2.4)
        self.play(FadeOut(c0), run_time=0.3)

        line.remove_updater(spin)
        c1 = cap("remove_updater(spin)",
                 "摘掉后角度冻结在最后一帧", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.8)
