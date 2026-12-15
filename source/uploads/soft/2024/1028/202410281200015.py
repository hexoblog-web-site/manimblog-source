# -*- coding: utf-8 -*-
"""u_range 绕大圈：缩小范围缺一个扇形，管道截面不受影响。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class URangeGap(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=65 * DEGREES, theta=-45 * DEGREES)
        title = self.hud(cn("u_range 绕大圈：缩小范围缺扇形", 26).to_edge(
            UP, buff=0.26))
        full = Torus(major_radius=1.7, minor_radius=0.4,
                     resolution=(24, 24),
                     checkerboard_colors=[BLUE_D, BLUE_E]).shift(LEFT * 2.5)
        gap = Torus(major_radius=1.7, minor_radius=0.4,
                    resolution=(24, 24), u_range=(0, 3 * PI / 2),
                    checkerboard_colors=[PURPLE_D, PURPLE_E]).shift(
                        RIGHT * 2.5)
        self.add(full, gap)
        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(full), run_time=1.0)
        self.play(FadeIn(gap), run_time=1.0)
        c0 = cap("u_range=(0, TAU)  vs  (0, 3*PI/2)",
                 "左边整圈，右边只画 3/4 大圈，缺 90 度扇形")
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("u -> big circle   v -> tube section",
                 "u_range 缩小缺扇形；v_range 缩小削外壳", TEAL_C)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.move_camera(phi=72 * DEGREES, theta=-20 * DEGREES, run_time=1.0)
        self.wait(1.4)
