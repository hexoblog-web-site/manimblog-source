# -*- coding: utf-8 -*-
"""v_range 绕管道截面：缩小只削外壳，不改变大圈半径。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class VRangeSlice(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=65 * DEGREES, theta=-45 * DEGREES)
        title = self.hud(cn("v_range 绕管道截面：缩小削外壳", 26).to_edge(
            UP, buff=0.26))
        full = Torus(major_radius=1.7, minor_radius=0.4,
                     resolution=(24, 24),
                     checkerboard_colors=[BLUE_D, BLUE_E]).shift(LEFT * 2.5)
        quarter = Torus(major_radius=1.7, minor_radius=0.4,
                        resolution=(24, 24), v_range=(0, PI / 2),
                        checkerboard_colors=[TEAL_D, TEAL_E]).shift(
                            RIGHT * 2.5)
        self.add(full, quarter)
        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(full), run_time=1.0)
        self.play(FadeIn(quarter), run_time=1.0)
        c0 = cap("v_range=(0, TAU)  vs  (0, PI/2)",
                 "左边整圈截面，右边只取 1/4 圈，露出碗状开口")
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("func: (R - r*cos v) * P - r*sin v * OUT",
                 "v=0 是内侧 R-r，v=PI 是外侧 R+r", TEAL_C)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.move_camera(phi=55 * DEGREES, theta=-60 * DEGREES, run_time=1.0)
        self.wait(1.4)
