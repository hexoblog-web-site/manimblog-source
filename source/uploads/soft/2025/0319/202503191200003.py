# -*- coding: utf-8 -*-
"""resolution 是（高度段数，圆周段数），段数少就看出折线。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class Resolution(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=72 * DEGREES, theta=-30 * DEGREES)
        title = self.hud(cn("resolution 决定一圈切几刀", 26).to_edge(UP, buff=0.26))
        specs = [(8, 8, BLUE_C), (24, 24, TEAL_C), (48, 48, ORANGE)]
        group = VGroup(*[Cylinder(radius=1.0, height=2.2, resolution=(u, v),
                                  color=col, checkerboard_colors=False,
                                  stroke_width=1.2, show_ends=False)
                         for u, v, col in specs])
        group.arrange(RIGHT, buff=1.8).shift(DOWN * 0.3)
        self.add(group)
        self.play(FadeIn(title), run_time=0.8)
        self.wait(0.5)

        c1 = self.hud(cap("resolution=(8, 8)", "左、中、右分别是 8 段、24 段、48 段"))
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.6)

        c2 = self.hud(cap("64 / 576 / 2304", "四边形个数就是两个段数相乘"))
        self.play(FadeOut(c1), FadeIn(c2), run_time=0.3)
        self.play(*[Rotate(o, 45 * DEGREES, axis=Z_AXIS) for o in group],
                  run_time=3.0, rate_func=smooth)
        self.wait(1.4)
