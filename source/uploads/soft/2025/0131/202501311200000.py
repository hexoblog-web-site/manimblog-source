# -*- coding: utf-8 -*-
"""Cube 是 VGroup：六个 Square 面，默认边长 2、填充 0.75。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class CubeDefault(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=70 * DEGREES, theta=-55 * DEGREES)
        title = self.hud(cn("立方体 = 六个方块拼成", 26).to_edge(
            UP, buff=0.26))
        axes = ThreeDAxes(x_range=[-2, 2, 1], y_range=[-2, 2, 1],
                          z_range=[-2, 2, 1],
                          x_length=4, y_length=4, z_length=4)
        cube = Cube()
        self.add(axes, cube)
        self.play(FadeIn(title), run_time=0.6)
        self.move_camera(phi=60 * DEGREES, theta=-35 * DEGREES, run_time=1.6)

        c0 = cap("Cube()  ->  side_length = 2",
                 "默认边长 2，宽高深都是 2", YELLOW)
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.5)
        self.play(FadeOut(c0), run_time=0.3)

        c1 = cap("len(cube.submobjects) = 6",
                 "六个 Square 面，每个 shade_in_3d=True", TEAL_C)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.5)
