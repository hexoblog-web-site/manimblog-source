# -*- coding: utf-8 -*-
"""radius 管大小，center 管位置，两者互不干扰。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class SizeAndCenter(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs

    def construct(self):
        self.set_camera_orientation(phi=70 * DEGREES, theta=-60 * DEGREES)
        title = cn("半径和球心，各管一件事", 26).to_edge(UP, buff=0.26)
        self.hud(title)
        spheres = VGroup()
        for r, center, col in ((0.7, [-2.2, 0, 0], TEAL_C),
                               (1.1, [0, 0, 0], BLUE_C),
                               (1.5, [2.6, 0, 0], ORANGE)):
            s = Sphere(radius=r, center=center, checkerboard_colors=False,
                       stroke_width=0, fill_color=col, fill_opacity=0.85)
            spheres.add(s)
        self.add(*spheres)
        self.play(FadeIn(title), run_time=0.7)
        c0 = cap("r = 0.7 / 1.1 / 1.5",
                 "半径只改大小，球心都留在各自原位", YELLOW)
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("center = [-2.2,0,0] / ORIGIN / [2.6,0,0]",
                 "球心最后用 shift 落位，不影响半径", TEAL_C)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c1), FadeOut(title), run_time=0.5)
