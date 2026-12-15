# -*- coding: utf-8 -*-
"""球体的五个参数：center / radius / resolution / u_range / v_range。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class SphereBasic(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs

    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-55 * DEGREES)
        title = cn("五个参数，一个曲面", 26).to_edge(UP, buff=0.26)
        self.hud(title)
        axes = ThreeDAxes(x_range=[-3, 3, 1], y_range=[-3, 3, 1],
                          z_range=[-3, 3, 1],
                          x_length=6, y_length=6, z_length=6)
        self.add(axes)
        s = Sphere(radius=1.4, center=[1.2, 0.8, 0.6],
                   checkerboard_colors=False, stroke_width=0,
                   fill_color=BLUE_C, fill_opacity=0.85)
        self.add(s)
        self.play(FadeIn(title), run_time=0.7)
        self.move_camera(phi=58 * DEGREES, theta=-35 * DEGREES, run_time=2.0)
        c0 = cap("Sphere(center, radius, resolution)",
                 "球心是三维点，其余四个参数管形状", YELLOW)
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("checkerboard_colors=False",
                 "不关棋盘格，传进去的颜色会被盖掉", ORANGE)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c1), FadeOut(title), run_time=0.5)
