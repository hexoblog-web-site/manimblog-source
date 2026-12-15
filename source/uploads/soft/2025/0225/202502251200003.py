# -*- coding: utf-8 -*-
"""u_range 是方位角，v_range 是极角，范围一缩就成半球。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class RangeAngles(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs

    def construct(self):
        self.set_camera_orientation(phi=66 * DEGREES, theta=-55 * DEGREES)
        title = cn("u 绕赤道，v 从南极走到北极", 26).to_edge(UP, buff=0.26)
        self.hud(title)
        kw = dict(radius=1.2, checkerboard_colors=False, stroke_width=0)
        full = Sphere(center=[-2.6, 0, 0], fill_color=BLUE_C, fill_opacity=0.85, **kw)
        half_u = Sphere(center=[0, 0, 0], u_range=(0, PI),
                        fill_color=TEAL_C, fill_opacity=0.85, **kw)
        half_v = Sphere(center=[2.6, 0, 0], v_range=(0, PI / 2),
                        fill_color=ORANGE, fill_opacity=0.85, **kw)
        self.add(full, half_u, half_v)
        self.play(FadeIn(title), run_time=0.7)
        c0 = cap("u_range=(0, TAU)  v_range=(0, PI)",
                 "完整球只走半圈极角，别把 v 写成 0~TAU", YELLOW)
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("u cut half / v cut half",
                 "两个角各管一个方向，合起来就是经度纬度", TEAL_C)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c1), FadeOut(title), run_time=0.5)
