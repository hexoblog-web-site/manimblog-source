# -*- coding: utf-8 -*-
"""Surface：resolution 决定曲面被切成多少块。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(
        Text(code, font="Consolas", font_size=17, color=color),
        cn(text, 17, color),
    ).arrange(DOWN, buff=0.08).to_edge(DOWN, buff=0.24)


class ResolutionFacets(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=62 * DEGREES, theta=-90 * DEGREES,
                                    zoom=1.0)
        title = cn("resolution 决定曲面被切成多少块", 26).to_edge(UP, buff=0.26)
        self.add_fixed_in_frame_mobjects(title)

        def wave(u, v):
            return np.array([u, v, 0.8 * np.sin(u * 1.4) * np.cos(v * 1.4)])

        kw = dict(checkerboard_colors=False, fill_color=TEAL,
                  fill_opacity=0.92, stroke_color=WHITE, stroke_width=1.5)
        left = Surface(wave, u_range=[-1.95, 1.95], v_range=[-1.95, 1.95],
                       resolution=(4, 4), **kw).shift(LEFT * 3.4 + UP * 0.15)
        right = Surface(wave, u_range=[-1.95, 1.95], v_range=[-1.95, 1.95],
                        resolution=(12, 12), **kw).shift(RIGHT * 3.4 + UP * 0.15)

        c1 = cap("resolution = (4, 4)", "左边只有 16 块，转折全在块与块之间")
        self.add_fixed_in_frame_mobjects(c1)
        self.play(FadeIn(c1), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(f) for f in left.list_of_faces],
                              lag_ratio=0.16, run_time=2.2))
        self.wait(0.6)

        c2 = cap("resolution = (12, 12)", "右边 144 块，接缝细到几乎看不见")
        self.add_fixed_in_frame_mobjects(c2)
        self.play(FadeOut(c1), run_time=0.25)
        self.play(FadeIn(c2), run_time=0.3)
        self.play(LaggedStart(*[FadeIn(f) for f in right.list_of_faces],
                              lag_ratio=0.01, run_time=1.8))
        self.wait(0.5)

        c3 = cap("block = 1 / resolution", "侧过来看：块越大，轮廓上的折线越明显")
        self.add_fixed_in_frame_mobjects(c3)
        self.play(FadeOut(c2), run_time=0.25)
        self.play(FadeIn(c3), run_time=0.3)
        self.move_camera(phi=62 * DEGREES, theta=-70 * DEGREES, run_time=2.6)
        self.wait(1.2)
