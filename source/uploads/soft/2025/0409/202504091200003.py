# -*- coding: utf-8 -*-
"""Surface：把 uv 平面上的方格逐点拽起来。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(
        Text(code, font="Consolas", font_size=17, color=color),
        cn(text, 17, color),
    ).arrange(DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class SurfaceWarp(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=66 * DEGREES, theta=-54 * DEGREES,
                                    zoom=1.0)
        ax = ThreeDAxes(x_range=[-2, 2, 1], y_range=[-2, 2, 1],
                        z_range=[-2, 2, 1], x_length=8.4, y_length=8.4,
                        z_length=3.8,
                        axis_config={"include_numbers": False,
                                     "stroke_width": 1.8, "color": GREY_B})
        ax.shift(UP * 0.35)
        title = cn("func 把 uv 平面上的方格拽成曲面", 26).to_edge(UP, buff=0.26)
        self.add_fixed_in_frame_mobjects(title)

        k = ValueTracker(0.0)
        surf = Surface(lambda u, v: ax.c2p(u, v, 0.0),
                       u_range=[-1.35, 1.35], v_range=[-1.35, 1.35],
                       resolution=(8, 8), checkerboard_colors=False,
                       fill_color=BLUE_D, fill_opacity=0.9,
                       stroke_color=BLUE_B, stroke_width=1.0)

        def upd(m):
            amp = k.get_value()
            for f in m.list_of_faces:
                pts = [ax.c2p(f.u1, f.v1, amp * (f.u1 ** 2 - f.v1 ** 2)),
                       ax.c2p(f.u2, f.v1, amp * (f.u2 ** 2 - f.v1 ** 2)),
                       ax.c2p(f.u2, f.v2, amp * (f.u2 ** 2 - f.v2 ** 2)),
                       ax.c2p(f.u1, f.v2, amp * (f.u1 ** 2 - f.v2 ** 2))]
                f.set_points_as_corners(pts + [pts[0]])

        surf.add_updater(upd)

        c0 = cap("k = 0", "8×8 块方格，先平铺在 z = 0 上")
        self.add_fixed_in_frame_mobjects(c0)
        self.play(FadeIn(ax), FadeIn(surf), FadeIn(c0), run_time=1.1)
        self.wait(0.7)

        c1 = cap("z = k·(u² − v²)", "k 一路升到 1，每块的四角按 func 走")
        self.add_fixed_in_frame_mobjects(c1)
        self.play(FadeOut(c0), run_time=0.25)
        self.play(FadeIn(c1), run_time=0.3)
        self.play(k.animate.set_value(1.0), run_time=3.2, rate_func=smooth)
        self.wait(0.6)

        c2 = cap("resolution = (8, 8)", "曲面就是 64 块被拉弯的小四边形")
        self.add_fixed_in_frame_mobjects(c2)
        self.play(FadeOut(c1), run_time=0.25)
        self.play(FadeIn(c2), run_time=0.3)
        self.wait(1.0)
