# -*- coding: utf-8 -*-
"""parallel_to / perpendicular_to 是类方法，返回新 Line3D，要自己上屏。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class Line3DDirections(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-50 * DEGREES)
        title = self.hud(cn("平行线与垂线：类方法造新对象", 26).to_edge(
            UP, buff=0.26))
        line = Line3D(start=[-1, -2, -1], end=[1, 2, 2],
                      thickness=0.04, color=BLUE_C)
        parallel = Line3D.parallel_to(line, point=UP * 2, length=4,
                                      color=YELLOW, thickness=0.04)
        perpendicular = Line3D.perpendicular_to(line, point=RIGHT * 2, length=4,
                                                color=RED, thickness=0.04)
        self.add(line)
        self.play(FadeIn(title), run_time=0.6)
        self.play(Create(line), run_time=1.0)

        c0 = cap("Line3D.parallel_to(line, point)",
                 "返回新 Line3D，不会自动上屏", YELLOW)
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.play(Create(parallel), run_time=1.0)
        self.wait(1.2)
        self.play(FadeOut(c0), run_time=0.3)

        c1 = cap("Line3D.perpendicular_to(line, point)",
                 "垂线也返回新对象，point 不能落在原线上", TEAL_C)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.play(Create(perpendicular), run_time=1.0)
        self.wait(1.8)
