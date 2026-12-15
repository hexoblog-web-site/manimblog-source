# -*- coding: utf-8 -*-
"""莫比乌斯环：用 Surface + 参数方程，u 绕一圈、v 横向宽度、半扭转。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


def mobius(u, v):
    r = 2 + v * np.cos(u / 2)
    return np.array([r * np.cos(u), r * np.sin(u), v * np.sin(u / 2)])


class MobiusDefault(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-50 * DEGREES)
        title = self.hud(cn("莫比乌斯环 = Surface + 参数方程", 26).to_edge(
            UP, buff=0.26))
        s = Surface(mobius, u_range=[0, TAU], v_range=[-0.6, 0.6],
                    resolution=(24, 8), checkerboard_colors=False,
                    fill_color=BLUE_C, fill_opacity=0.9, stroke_width=0)
        self.add(s)
        self.play(FadeIn(title), run_time=0.6)
        self.begin_ambient_camera_rotation(rate=0.18)

        c0 = cap("u in [0, TAU]   v in [-0.6, 0.6]",
                 "u 绕一圈，v 是纸条横向宽度", YELLOW)
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(2.2)
        self.play(FadeOut(c0), run_time=0.3)

        c1 = cap("r = 2 + v*cos(u/2)",
                 "半径随 u/2 变化，转一圈正好半扭", TEAL_C)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(2.4)
        self.stop_ambient_camera_rotation()
