# -*- coding: utf-8 -*-
"""resolution 决定切几刀：面片数是 res_u 乘 res_v。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ResolutionGrid(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs

    def construct(self):
        self.set_camera_orientation(phi=72 * DEGREES, theta=-60 * DEGREES)
        title = cn("一圈切几刀，球体就有多细", 26).to_edge(UP, buff=0.26)
        self.hud(title)
        specs = [(4, [-2.6, 0, 0], ORANGE), (8, [0, 0, 0], TEAL_C),
                 (16, [2.6, 0, 0], BLUE_C)]
        spheres = VGroup()
        for res, center, col in specs:
            s = Sphere(radius=1.05, resolution=res, center=center,
                       checkerboard_colors=False, stroke_width=0.5,
                       stroke_color=WHITE, fill_color=col, fill_opacity=0.8)
            spheres.add(s)
        self.add(*spheres)
        self.play(FadeIn(title), run_time=0.7)
        c0 = cap("resolution = 4 / 8 / 16",
                 "面片数分别是 16 / 64 / 256，棱随刀数变少", YELLOW)
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("len(sphere.submobjects) = res_u * res_v",
                 "曲面点集是空的，面片都挂在 submobjects", TEAL_C)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c1), FadeOut(title), run_time=0.5)
