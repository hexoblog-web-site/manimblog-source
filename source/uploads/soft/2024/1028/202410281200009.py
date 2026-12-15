# -*- coding: utf-8 -*-
"""两个半径分工：major_radius 放大圈，minor_radius 加粗管道。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class RadiusCompare(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=65 * DEGREES, theta=-45 * DEGREES)
        title = self.hud(cn("两个半径：R 管大小，r 管粗细", 26).to_edge(
            UP, buff=0.26))
        self.play(FadeIn(title), run_time=0.5)

        # 阶段一：只改 R
        small_r = Torus(major_radius=1.3, minor_radius=0.32,
                        resolution=(24, 24),
                        checkerboard_colors=[BLUE_D, BLUE_E]).shift(LEFT * 2.6)
        big_r = Torus(major_radius=2.3, minor_radius=0.32,
                      resolution=(24, 24),
                      checkerboard_colors=[TEAL_D, TEAL_E]).shift(RIGHT * 2.6)
        self.add(small_r, big_r)
        self.play(FadeIn(small_r, big_r), run_time=1.2)
        c0 = cap("R=1.3  vs  R=2.3   (r=0.32)",
                 "major_radius 越大，大圈越宽，管道粗细不变")
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c0), run_time=0.3)
        self.play(FadeOut(small_r, big_r), run_time=0.5)

        # 阶段二：只改 r
        thin = Torus(major_radius=1.8, minor_radius=0.14,
                     resolution=(24, 24),
                     checkerboard_colors=[GREEN_D, GREEN_E]).shift(LEFT * 2.6)
        thick = Torus(major_radius=1.8, minor_radius=0.78,
                      resolution=(24, 24),
                      checkerboard_colors=[PURPLE_D, PURPLE_E]).shift(
                          RIGHT * 2.6)
        self.add(thin, thick)
        self.play(FadeIn(thin, thick), run_time=1.2)
        c1 = cap("r=0.14  vs  r=0.78   (R=1.8)",
                 "minor_radius 越大，管道越粗，大圈位置不变", TEAL_C)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.8)
