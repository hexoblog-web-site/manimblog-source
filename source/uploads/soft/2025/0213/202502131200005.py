# -*- coding: utf-8 -*-
"""resolution 与 func：母线 u 与方位角 v 拼出锥面。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ConeSurface(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-90 * DEGREES)
        title = self.hud(cn("面片数与取点函数", 26).to_edge(UP, buff=0.26))
        specs = [(8, BLUE_C, "8"), (16, TEAL_C, "16"), (32, ORANGE, "32")]
        cones = VGroup()
        for res, col, _ in specs:
            c = Cone(base_radius=0.9, height=1.6, resolution=res,
                     fill_color=col, fill_opacity=0.85,
                     checkerboard_colors=False, stroke_width=0)
            cones.add(c)
        cones.arrange(RIGHT, buff=1.8)
        self.add(cones)
        self.play(FadeIn(title), run_time=0.6)
        self.move_camera(phi=58 * DEGREES, theta=-90 * DEGREES, run_time=1.5)

        c0 = cap("resolution = 8 / 16 / 32",
                 "每个方向的采样数，面片数是它的平方", YELLOW)
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.4)
        self.play(FadeOut(c0), run_time=0.3)

        c1 = cap("func(u, v)",
                 "u 走母线，v 绕方位角", TEAL_C)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.4)
        self.play(FadeOut(c1), run_time=0.3)

        c2 = cap("theta = PI - arctan(r / h)",
                 "半顶角由半径与高算出", ORANGE)
        self.hud(c2)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(1.6)
