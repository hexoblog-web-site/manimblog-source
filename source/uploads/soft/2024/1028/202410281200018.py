# -*- coding: utf-8 -*-
"""resolution 按渲染器取默认：Cairo (24,24)，OpenGL (101,101)。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ResolutionCompare(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=65 * DEGREES, theta=-45 * DEGREES)
        title = self.hud(cn("resolution 管曲面网格密度", 26).to_edge(
            UP, buff=0.26))
        coarse = Torus(major_radius=1.7, minor_radius=0.4,
                       resolution=(10, 10),
                       checkerboard_colors=[GREEN_D, GREEN_E]).shift(
                           LEFT * 2.5)
        fine = Torus(major_radius=1.7, minor_radius=0.4,
                     resolution=(60, 60),
                     checkerboard_colors=[BLUE_D, BLUE_E]).shift(
                         RIGHT * 2.5)
        self.add(coarse, fine)
        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(coarse), run_time=1.0)
        self.play(FadeIn(fine), run_time=1.0)
        c0 = cap("resolution=(10,10)  vs  (60,60)",
                 "左低分辨率能看见面片，右边边缘明显更圆润")
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("None -> Cairo (24,24) / OpenGL (101,101)",
                 "不传 resolution 时，按当前渲染器分支取默认值", TEAL_C)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.move_camera(phi=58 * DEGREES, theta=-75 * DEGREES, run_time=1.0)
        self.wait(1.4)
