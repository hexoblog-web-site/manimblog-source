# -*- coding: utf-8 -*-
"""机位与描边：斜机位才看出扭转，描边能看网格走向。"""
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


class CameraAndStroke(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=90 * DEGREES, theta=-90 * DEGREES)
        title = self.hud(cn("俯视看不出扭转，斜机位才行", 26).to_edge(
            UP, buff=0.26))
        s = Surface(mobius, u_range=[0, TAU], v_range=[-0.6, 0.6],
                    resolution=(24, 8), checkerboard_colors=False,
                    fill_color=TEAL_C, fill_opacity=0.85,
                    stroke_color=WHITE, stroke_width=0.8)
        self.add(s)
        self.play(FadeIn(title), run_time=0.6)

        c0 = cap("phi = 90, theta = -90",
                 "俯视：只看到圆环，扭转被压扁", YELLOW)
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.3)
        self.play(FadeOut(c0), run_time=0.3)

        self.move_camera(phi=65 * DEGREES, theta=-50 * DEGREES, run_time=1.8)
        c1 = cap("phi = 65, theta = -50",
                 "斜机位：半扭转和网格走向都清楚", TEAL_C)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c1), run_time=0.3)

        c2 = cap("stroke_color / stroke_width",
                 "描边打开，能沿网格看出纸带的走向", ORANGE)
        self.hud(c2)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(1.6)
