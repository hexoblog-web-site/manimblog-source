# -*- coding: utf-8 -*-
"""radius 定粗细、height 定长短，两个数就定死了 u_range。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class SizeParams(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-40 * DEGREES)
        title = self.hud(cn("radius 管粗细，height 管长短", 26).to_edge(UP, buff=0.26))
        specs = [(1.2, 2.6, BLUE_C), (0.7, 2.6, TEAL_C), (1.2, 1.3, ORANGE)]
        group = VGroup(*[Cylinder(radius=r, height=h, color=col,
                                  checkerboard_colors=False, stroke_width=0)
                         for r, h, col in specs])
        group.arrange(RIGHT, buff=1.8).shift(DOWN * 0.3)
        self.add(group)
        self.play(FadeIn(title), run_time=0.8)
        self.wait(0.5)

        c1 = self.hud(cap("r=1.2 h=2.6 | r=0.7 h=2.6 | r=1.2 h=1.3",
                          "左中右三个尺寸：粗细变一次，长短变一次"))
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.6)

        c2 = self.hud(cap("u_range = (-height/2, height/2)",
                          "高度方向直通 u，两个值由 height 算出来"))
        self.play(FadeOut(c1), FadeIn(c2), run_time=0.3)
        self.move_camera(phi=78 * DEGREES, theta=25 * DEGREES, run_time=2.8)
        self.wait(1.4)
