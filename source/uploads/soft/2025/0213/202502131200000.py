# -*- coding: utf-8 -*-
"""圆锥六个参数：base_radius / height / direction / show_base / v_range / u_min。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ConeBasic(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-55 * DEGREES)
        title = self.hud(cn("六个参数，一个锥面", 26).to_edge(UP, buff=0.26))
        axes = ThreeDAxes(x_range=[-2, 2, 1], y_range=[-2, 2, 1],
                          z_range=[-2, 2, 1],
                          x_length=4, y_length=4, z_length=4)
        cone = Cone(base_radius=1.1, height=2.0, fill_color=BLUE_C,
                    fill_opacity=0.85, checkerboard_colors=False,
                    stroke_width=0)
        self.add(axes, cone)
        self.play(FadeIn(title), run_time=0.6)
        self.move_camera(phi=58 * DEGREES, theta=-35 * DEGREES, run_time=1.6)

        c0 = cap("Cone(base_radius, height)",
                 "底面半径与高，决定锥体形状", YELLOW)
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.3)
        self.play(FadeOut(c0), run_time=0.3)

        c1 = cap("checkerboard_colors = False",
                 "默认就是 False，锥面不会变棋盘格", TEAL_C)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.4)
        self.play(FadeOut(c1), run_time=0.3)

        c2 = cap("len(submobjects) = 1026",
                 "32 x 32 面片 + 底面 + 两个端点", ORANGE)
        self.hud(c2)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(1.5)
