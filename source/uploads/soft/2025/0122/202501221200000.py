# -*- coding: utf-8 -*-
"""Dot3D 本质是 Sphere：radius 管大小，resolution 管球面面片，points 为空。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class Dot3DBasic(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-50 * DEGREES)
        title = self.hud(cn("Dot3D 本质是个小球", 26).to_edge(
            UP, buff=0.26))
        axes = ThreeDAxes(x_range=[-3, 3, 1], y_range=[-3, 3, 1],
                          z_range=[-3, 3, 1], x_length=6, y_length=6, z_length=5)
        d1 = Dot3D(point=axes.c2p(1, 1, 1), color=WHITE)
        d2 = Dot3D(point=axes.c2p(-1.5, -1, 1.5), radius=0.22,
                   color=RED)
        self.add(axes, d1, d2)
        self.play(FadeIn(title), run_time=0.6)

        c0 = cap("Dot3D(point, radius=0.08)",
                 "默认白色小球，radius 0.08，直径 0.16", YELLOW)
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.6)
        self.play(FadeOut(c0), run_time=0.3)

        c1 = cap("radius=0.22  color=RED",
                 "大红点是自定义半径和颜色，位置用 c2p 换算", TEAL_C)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(2.0)
