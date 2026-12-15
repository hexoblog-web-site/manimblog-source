# -*- coding: utf-8 -*-
"""perpendicular_to 的坑：point 落在原线上会抛 ValueError。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class PerpendicularTrap(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-50 * DEGREES)
        title = self.hud(cn("垂线的 point 不能落在原线上", 26).to_edge(
            UP, buff=0.26))
        line = Line3D(start=[-1, -2, -1], end=[1, 2, 2],
                      thickness=0.04, color=BLUE_C)
        good = Line3D.perpendicular_to(line, point=RIGHT * 2, length=4,
                                       color=TEAL_C, thickness=0.04)
        bad_point = Dot3D(point=line.start, radius=0.16, color=RED)
        self.add(line, good, bad_point)
        self.play(FadeIn(title), run_time=0.6)
        self.play(FadeIn(line), FadeIn(good), FadeIn(bad_point), run_time=1.2)

        c0 = cap("norm = cross(vect, point - start)",
                 "叉积为零向量时无法确定垂线方向", YELLOW)
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c0), run_time=0.3)

        c1 = cap("point = line.start  ->  ValueError",
                 "红点落在线上时构造失败：Could not find the perpendicular", RED)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(2.2)
