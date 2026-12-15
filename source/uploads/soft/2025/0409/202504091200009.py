# -*- coding: utf-8 -*-
"""Surface：fill_color 会被默认棋盘格颜色盖掉。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(
        Text(code, font="Consolas", font_size=17, color=color),
        cn(text, 17, color),
    ).arrange(DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class FillColorTrap(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=58 * DEGREES, theta=-90 * DEGREES,
                                    zoom=1.0)
        title = cn("为什么 fill_color 不生效", 26).to_edge(UP, buff=0.26)
        self.add_fixed_in_frame_mobjects(title)

        def saddle(u, v):
            return np.array([u, v, 0.45 * u * v])

        kw = dict(u_range=[-1.85, 1.85], v_range=[-1.85, 1.85],
                  resolution=(8, 8), fill_opacity=0.95,
                  stroke_color=GREY_B, stroke_width=0.8)
        left = Surface(saddle, fill_color=RED, **kw).shift(LEFT * 3.3 + UP * 0.25)
        right = Surface(saddle, fill_color=RED, checkerboard_colors=False,
                        **kw).shift(RIGHT * 3.3 + UP * 0.25)

        l1 = Text("Surface(fill_color=RED)", font="Consolas", font_size=12,
                  color=YELLOW).move_to(np.array([-3.5, 2.8, 0]))
        l2 = Text("checkerboard_colors=False", font="Consolas", font_size=12,
                  color=YELLOW).move_to(np.array([3.5, 2.8, 0]))
        self.add_fixed_in_frame_mobjects(l1, l2)

        c0 = cap("fill_color = RED", "默认棋盘格颜色把它盖住，看到的是蓝色")
        self.add_fixed_in_frame_mobjects(c0)
        self.play(FadeIn(left), FadeIn(l1), FadeIn(c0), run_time=1.2)
        self.wait(1.0)

        c1 = cap("checkerboard_colors = False", "不填默认棋盘，fill_color 才说话")
        self.add_fixed_in_frame_mobjects(c1)
        self.play(FadeIn(right), FadeIn(l2), run_time=1.2)
        self.play(FadeOut(c0), run_time=0.25)
        self.play(FadeIn(c1), run_time=0.3)
        self.move_camera(phi=58 * DEGREES, theta=-64 * DEGREES, run_time=2.2)
        self.wait(1.2)
