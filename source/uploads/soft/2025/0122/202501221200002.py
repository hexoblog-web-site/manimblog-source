# -*- coding: utf-8 -*-
"""Line3D 本质是 Cylinder：start/end/thickness，points 为空。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class Line3DBasic(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-50 * DEGREES)
        title = self.hud(cn("Line3D 本质是圆柱", 26).to_edge(
            UP, buff=0.26))
        axes = ThreeDAxes(x_range=[-3, 3, 1], y_range=[-3, 3, 1],
                          z_range=[-3, 3, 1], x_length=6, y_length=6, z_length=5)
        lines = VGroup(
            Line3D(start=[-2, -1, 0], end=[2, 1, 0], thickness=0.02,
                   color=BLUE_C),
            Line3D(start=[-2, -1, 1], end=[2, 1, 1], thickness=0.06,
                   color=ORANGE),
        )
        self.add(axes, lines)
        self.play(FadeIn(title), run_time=0.6)

        c0 = cap("Line3D(start, end, thickness)",
                 "起点终点给三维坐标，thickness 是圆柱半径", YELLOW)
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.6)
        self.play(FadeOut(c0), run_time=0.3)

        c1 = cap("thickness=0.02  vs  0.06",
                 "上面橙线更粗，两根线自身 points 都是 0", TEAL_C)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(2.0)
