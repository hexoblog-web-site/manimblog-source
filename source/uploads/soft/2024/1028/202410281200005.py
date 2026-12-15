# -*- coding: utf-8 -*-
"""标准环面：Torus 是 Surface 子类，源码只存 R、r，u 绕大圈、v 绕截面。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class TorusBasics(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=65 * DEGREES, theta=-45 * DEGREES)
        title = self.hud(cn("标准环面：R 管大小，r 管粗细", 26).to_edge(
            UP, buff=0.26))
        torus = Torus(major_radius=2.5, minor_radius=0.5,
                      resolution=(30, 30),
                      checkerboard_colors=[BLUE_D, BLUE_E])
        self.add(torus)
        self.play(FadeIn(title), run_time=0.6)
        self.play(FadeIn(torus), run_time=1.6)
        c0 = cap("Torus(major_radius=2.5, minor_radius=0.5)",
                 "R=2.5 定大圈半径，r=0.5 定管道半径")
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.6)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("self.R / self.r",
                 "源码只存 R、r；major_radius 不是属性", TEAL_C)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.move_camera(phi=58 * DEGREES, theta=-70 * DEGREES, run_time=1.0)
        self.wait(1.4)
