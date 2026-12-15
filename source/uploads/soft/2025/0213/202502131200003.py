# -*- coding: utf-8 -*-
"""show_base 与 u_min：一个加底面，一个把尖顶削平。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ConeBase(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=66 * DEGREES, theta=-55 * DEGREES)
        title = self.hud(cn("底面与尖顶：一个开关，一个半径", 26).to_edge(
            UP, buff=0.26))
        left = Cone(base_radius=1.0, height=1.8, show_base=False,
                    fill_color=BLUE_C, fill_opacity=0.85,
                    checkerboard_colors=False, stroke_width=0)
        left.shift(LEFT * 2.2)
        self.add(left)
        self.play(FadeIn(title), run_time=0.6)
        self.move_camera(phi=58 * DEGREES, theta=-35 * DEGREES, run_time=1.5)

        c0 = cap("show_base = False",
                 "默认不给底面，锥体是空心的", YELLOW)
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c0), run_time=0.3)

        right = Cone(base_radius=1.0, height=1.8, show_base=True,
                     fill_color=TEAL_C, fill_opacity=0.85,
                     checkerboard_colors=False, stroke_width=0)
        right.shift(RIGHT * 2.2)
        self.add(right)
        c1 = cap("show_base = True",
                 "多一个 base_circle，submobjects 1026 -> 1027", TEAL_C)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.5)
        self.play(FadeOut(c1), run_time=0.3)

        c2 = cap("u_min = 0.35",
                 "顶点半径，给正值就把尖顶截平", ORANGE)
        self.hud(c2)
        self.play(FadeIn(c2), run_time=0.5)
        flat = Cone(base_radius=1.0, height=1.8, u_min=0.35,
                    fill_color=ORANGE, fill_opacity=0.85,
                    checkerboard_colors=False, stroke_width=0)
        flat.scale(0.75).move_to(RIGHT * 4.2 + DOWN * 0.3)
        self.add(flat)
        self.wait(1.6)
