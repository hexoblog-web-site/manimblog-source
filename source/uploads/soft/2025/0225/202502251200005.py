# -*- coding: utf-8 -*-
"""相机角度决定看到什么：正俯视、侧视、斜视。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class CameraAngles(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs

    def construct(self):
        self.set_camera_orientation(phi=0, theta=-90 * DEGREES)
        title = cn("球体是三维的，机位要对", 26).to_edge(UP, buff=0.26)
        self.hud(title)
        axes = ThreeDAxes(x_range=[-2, 2, 1], y_range=[-2, 2, 1],
                          z_range=[-2, 2, 1],
                          x_length=5, y_length=5, z_length=5)
        self.add(axes)
        s = Sphere(radius=1.25, checkerboard_colors=False, stroke_width=0,
                   fill_color=BLUE_C, fill_opacity=0.9)
        self.add(s)
        self.play(FadeIn(title), run_time=0.7)
        c0 = cap("phi=0, theta=-90",
                 "正俯视只看到一个圆，看不出立体", ORANGE)
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(0.9)
        self.play(FadeOut(c0), run_time=0.3)
        self.move_camera(phi=90 * DEGREES, theta=-60 * DEGREES, run_time=2.0)
        c1 = cap("phi=90, theta=-60",
                 "抬到赤道高度，经纬网格一下显出来", TEAL_C)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(0.9)
        self.play(FadeOut(c1), run_time=0.3)
        self.move_camera(phi=55 * DEGREES, theta=-35 * DEGREES, run_time=2.0)
        c2 = cap("phi=55, theta=-35",
                 "斜视最常用，立体感最强", YELLOW)
        self.hud(c2)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(0.9)
        self.play(FadeOut(c2), FadeOut(title), run_time=0.5)
