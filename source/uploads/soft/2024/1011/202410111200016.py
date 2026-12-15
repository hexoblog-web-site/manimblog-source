# -*- coding: utf-8 -*-
"""c2p(coords_to_point) 把 (x, y, z) 数值坐标换成屏幕上的三维点。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class CoordToPoint(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=65 * DEGREES, theta=-50 * DEGREES)
        title = self.hud(cn("c2p：坐标值换成屏幕上的点", 26).to_edge(
            UP, buff=0.26))
        axes = ThreeDAxes(x_range=[-3, 3], y_range=[-3, 3], z_range=[-2, 2],
                          x_length=6, y_length=6, z_length=4)
        coords = [(2, 1, 1), (-2, 2, -1), (1, -2, 1), (-1, -1, 2)]
        dots = VGroup(*[Dot3D(axes.c2p(*c), radius=0.11, color=YELLOW)
                        for c in coords])
        origin = Dot3D(axes.c2p(0, 0, 0), radius=0.11, color=WHITE)
        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(axes), run_time=1.0)
        self.play(FadeIn(origin), run_time=0.3)
        self.play(LaggedStart(*[FadeIn(d) for d in dots],
                              lag_ratio=0.2, run_time=1.2))
        c0 = cap("p = axes.c2p(2, 1, 1)",
                 "c2p 返回 np.ndarray 三维点，交给 Dot3D 等 3D 物件")
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.4)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("c2p == coords_to_point wrapper",
                 "它是 coords_to_point 的简写包装，向量化传 list 也行", TEAL_C)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.move_camera(phi=58 * DEGREES, theta=-70 * DEGREES, run_time=1.0)
        self.wait(1.2)
