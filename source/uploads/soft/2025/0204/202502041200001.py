# -*- coding: utf-8 -*-
"""正转与反转：换一个 updater 就能改方向。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class SpinReverse(Scene):
    def construct(self):
        title = cn("正转两秒，再反转两秒", 26).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        guide = Circle(radius=1.5, color=GREY_D, stroke_width=1.5)
        fixed = Line(ORIGIN, LEFT * 1.5, color=WHITE, stroke_width=4,
                     stroke_opacity=0.6)
        line = Line(ORIGIN, LEFT * 1.5, color=YELLOW, stroke_width=7)
        self.play(Create(guide), Create(fixed), Create(line), run_time=0.9)

        def forth(mob, dt):
            mob.rotate_about_origin(dt)

        def back(mob, dt):
            mob.rotate_about_origin(-dt)

        c0 = cap("updater_forth: +dt",
                 "每帧正转 dt 弧度", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        line.add_updater(forth)
        self.wait(2.2)
        self.play(FadeOut(c0), run_time=0.3)

        line.remove_updater(forth)
        line.add_updater(back)
        c1 = cap("updater_back: -dt",
                 "换函数对象，方向立刻反过来", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(2.2)
        self.play(FadeOut(c1), run_time=0.3)

        line.remove_updater(back)
        c2 = cap("remove_updater(back)",
                 "最后停在反转结束的角度", ORANGE)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(1.6)
