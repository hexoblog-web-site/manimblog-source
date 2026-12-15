# -*- coding: utf-8 -*-
"""基本极坐标平面：add_coordinates() 返回 self，标签并入平面组一起淡入。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class PolarPlaneBasics(Scene):
    def construct(self):
        title = cn("基本极坐标平面 PolarPlane", 30).to_edge(UP, buff=0.3)
        plane = PolarPlane(size=5.4, radius_max=4.0, radius_step=1,
                           azimuth_step=8, azimuth_label_font_size=20)
        plane.add_coordinates()
        self.play(FadeIn(title), run_time=0.6)
        self.play(FadeIn(plane), run_time=1.6)
        c0 = cap("PolarPlane(size=6, radius_max=4, azimuth_step=8)",
                 "同心圆是半径刻度，射线是角度刻度")
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(2.0)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("plane.add_coordinates() -> self",
                 "标签已并入平面组，淡入时一起上屏", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.8)
