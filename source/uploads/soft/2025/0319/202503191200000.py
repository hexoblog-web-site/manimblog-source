# -*- coding: utf-8 -*-
"""正视时圆柱只是矩形，把相机抬起来才看得见侧壁。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class FlatTo3D(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=0, theta=-90 * DEGREES)
        title = self.hud(cn("正对着看，圆柱只是一个矩形", 26).to_edge(UP, buff=0.26))
        c = Cylinder(radius=1.2, height=2.6, color=BLUE_C,
                     checkerboard_colors=False, stroke_width=0)
        self.add(c)
        self.play(FadeIn(title), run_time=0.8)
        self.wait(0.6)

        c1 = self.hud(cap("phi=0, theta=-90°", "相机沿 -z 看，高度方向压在纸面上"))
        self.play(FadeIn(c1), run_time=0.4)
        self.wait(1.2)

        c2 = self.hud(cap("move_camera(phi=70°, theta=-30°)", "把相机抬到 70°，侧壁和顶面才出现"))
        self.play(FadeOut(c1), FadeIn(c2), run_time=0.3)
        self.move_camera(phi=70 * DEGREES, theta=-30 * DEGREES, run_time=3.0)
        self.wait(1.0)

        c3 = self.hud(cap("ThreeDScene", "先用 set_camera_orientation 摆好机位，再谈参数"))
        self.play(FadeOut(c2), FadeIn(c3), run_time=0.3)
        self.move_camera(theta=20 * DEGREES, run_time=2.4)
        self.wait(1.4)
