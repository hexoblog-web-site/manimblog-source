# -*- coding: utf-8 -*-
"""三维坐标轴的范围、显示长度与刻度步长；add_coordinates 给三轴加刻度。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class AxesRangeTicks(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=65 * DEGREES, theta=-50 * DEGREES)
        title = self.hud(cn("三维坐标轴：范围、长度与刻度", 26).to_edge(
            UP, buff=0.26))
        axes = ThreeDAxes(x_range=(-5, 5, 1.5), y_range=(-3, 3, 1),
                          z_range=(-2, 2, 0.5), x_length=8, y_length=5,
                          z_length=4)
        axes.add_coordinates()
        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(axes), run_time=1.4)
        c0 = cap("x_range=(-5,5,1.5)  y=(-3,3,1)  z=(-2,2,0.5)",
                 "range 第三位是刻度步长，不是分点个数")
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.6)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("x_length=8  y_length=5  z_length=4",
                 "length 是屏幕显示长度，与数值范围彼此独立", TEAL_C)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.move_camera(phi=58 * DEGREES, theta=-70 * DEGREES, run_time=1.0)
        self.wait(1.4)
