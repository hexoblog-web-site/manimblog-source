# -*- coding: utf-8 -*-
"""base_radius 与 height：一个管底面粗细，一个管尖顶高低。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ConeSize(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=66 * DEGREES, theta=-90 * DEGREES)
        title = self.hud(cn("半径管粗细，高管长短", 26).to_edge(UP, buff=0.26))
        specs = [
            (0.7, 2.0, BLUE_C, "r = 0.7  h = 2.0"),
            (1.3, 2.0, TEAL_C, "r = 1.3  h = 2.0"),
            (1.3, 1.0, ORANGE, "r = 1.3  h = 1.0"),
        ]
        cones = VGroup()
        for r, h, col, _ in specs:
            c = Cone(base_radius=r, height=h, fill_color=col,
                     fill_opacity=0.85, checkerboard_colors=False,
                     stroke_width=0, resolution=16)
            cones.add(c)
        cones.arrange(RIGHT, buff=1.6)
        self.add(cones)
        self.play(FadeIn(title), run_time=0.6)
        self.move_camera(phi=58 * DEGREES, theta=-90 * DEGREES, run_time=1.5)

        labels = VGroup(*[
            cn(t, 15, col).move_to(LEFT * 4.4 + DOWN * 2.5 + RIGHT * i * 4.4)
            for i, (_, _, col, t) in enumerate(specs)
        ])
        self.hud(labels)
        self.play(FadeIn(labels), run_time=0.5)

        c0 = cap("u_range = (0, sqrt(r*r + h*h))",
                 "u 是母线长度，不是角度", YELLOW)
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.6)
