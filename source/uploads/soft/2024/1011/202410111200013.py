# -*- coding: utf-8 -*-
"""plot_surface 画 z = x^2 + y^2 抛物面；返回的 Surface 必须自己上屏。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class SurfacePlot(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=65 * DEGREES, theta=-50 * DEGREES)
        title = self.hud(cn("plot_surface 绘制三维曲面", 26).to_edge(
            UP, buff=0.26))
        axes = ThreeDAxes(x_range=[-3, 3], y_range=[-3, 3], z_range=[-1, 3],
                          x_length=6, y_length=6, z_length=4)
        surface = axes.plot_surface(
            lambda u, v: u ** 2 + v ** 2,
            u_range=[-1, 1], v_range=[-1, 1], resolution=(24, 24),
            checkerboard_colors=[BLUE_D, BLUE_E],
            fill_opacity=0.85, stroke_width=0.5,
        )
        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(axes), run_time=1.0)
        self.play(FadeIn(surface), run_time=1.6)
        c0 = cap("plot_surface(lambda u,v: u**2+v**2)",
                 "function 是二元函数，内部走 c2p(u, v, f(u, v))")
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.4)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("surface = ...  # then self.play(FadeIn(surface))",
                 "只构造不 add，画面全黑；u/v 范围与坐标轴范围独立", TEAL_C)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.move_camera(phi=58 * DEGREES, theta=-68 * DEGREES, run_time=1.0)
        self.wait(1.2)
