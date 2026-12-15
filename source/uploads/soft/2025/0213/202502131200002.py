# -*- coding: utf-8 -*-
"""v_range 是方位角：给整圈是完整圆锥，给半圈就缺一片侧面。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ConeVRange(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=70 * DEGREES, theta=-90 * DEGREES)
        title = self.hud(cn("v_range 管绕轴扫多少圈", 26).to_edge(
            UP, buff=0.26))
        specs = [
            ((0, TAU), BLUE_C, "TAU"),
            ((0, PI), TEAL_C, "PI"),
            ((0, PI / 2), ORANGE, "PI / 2"),
        ]
        cones = VGroup()
        for vr, col, _ in specs:
            c = Cone(base_radius=1.0, height=1.8, v_range=vr,
                     fill_color=col, fill_opacity=0.85,
                     checkerboard_colors=False, stroke_width=0,
                     resolution=20)
            cones.add(c)
        cones.arrange(RIGHT, buff=1.8)
        self.add(cones)
        self.play(FadeIn(title), run_time=0.6)
        self.move_camera(phi=60 * DEGREES, theta=-90 * DEGREES, run_time=1.5)

        c0 = cap("v_range = (0, TAU)  /  (0, PI)  /  (0, PI/2)",
                 "方位角只扫一部分，侧面就缺一块", YELLOW)
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
