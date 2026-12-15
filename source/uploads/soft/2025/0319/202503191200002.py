# -*- coding: utf-8 -*-
"""v_range 是绕轴的方位角，切成半周就是一个开口的槽。"""
import numpy as np
from manim import *

TAU = 2 * np.pi


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class VRange(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=70 * DEGREES, theta=-35 * DEGREES)
        title = self.hud(cn("v_range 说的是绕轴转多少", 26).to_edge(UP, buff=0.26))
        specs = [(0, TAU, BLUE_C), (0, np.pi, TEAL_C), (0, 1.5 * np.pi, ORANGE)]
        group = VGroup(*[Cylinder(radius=1.0, height=2.4, v_range=(a, b),
                                  color=col, checkerboard_colors=False,
                                  stroke_width=0)
                         for a, b, col in specs])
        group.arrange(RIGHT, buff=1.8).shift(DOWN * 0.3)
        self.add(group)
        self.play(FadeIn(title), run_time=0.8)
        self.wait(0.5)

        c1 = self.hud(cap("v_range=(0, 2π)", "左 整周，中 半周，右 四分之三周"))
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.6)

        c2 = self.hud(cap("v_range=(0, π)", "绕轴一转，缺口那一侧就露出来了"))
        self.play(FadeOut(c1), FadeIn(c2), run_time=0.3)
        self.play(*[Rotate(o, 80 * DEGREES, axis=Z_AXIS) for o in group],
                  run_time=3.4, rate_func=smooth)
        self.wait(1.2)

        c3 = self.hud(cap("add_bases()", "补的是高度两端，不是这个口子"))
        self.play(FadeOut(c2), FadeIn(c3), run_time=0.3)
        self.wait(1.6)
