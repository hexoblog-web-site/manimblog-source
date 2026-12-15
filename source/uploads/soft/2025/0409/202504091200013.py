# -*- coding: utf-8 -*-
"""set_fill_by_checkerboard：按 (u_index + v_index) 取色。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(
        Text(code, font="Consolas", font_size=17, color=color),
        cn(text, 17, color),
    ).arrange(DOWN, buff=0.08).to_edge(DOWN, buff=0.24)


class CheckerRule(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=14 * DEGREES, theta=-90 * DEGREES,
                                    zoom=1.0)
        title = cn("棋盘着色按面下标的和取色", 26).to_edge(UP, buff=0.26)
        self.add_fixed_in_frame_mobjects(title)

        surf = Surface(lambda u, v: np.array([u, v, 0.0]),
                       u_range=[-2.1, 2.1], v_range=[-2.1, 2.1],
                       resolution=(4, 4), checkerboard_colors=False,
                       fill_color=GREY_D, fill_opacity=0.35,
                       stroke_color=WHITE, stroke_width=1.3)
        faces = surf.list_of_faces
        labels = VGroup(*[
            Text("%d" % (f.u_index + f.v_index), font="Consolas",
                 font_size=24, color=WHITE).move_to(f.get_center() + OUT * 0.02)
            for f in faces])

        c0 = cap("u_index + v_index", "16 块面，每块把自己的下标和写在脸上")
        self.add_fixed_in_frame_mobjects(c0)
        self.play(FadeIn(surf), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(l) for l in labels],
                              lag_ratio=0.05, run_time=1.4))
        self.wait(0.8)

        col2 = [RED, BLUE_D]
        c1 = cap("(i + j) % 2", "两种颜色：相邻的块必然不同色")
        self.add_fixed_in_frame_mobjects(c1)
        self.play(FadeOut(c0), run_time=0.25)
        self.play(FadeIn(c1), run_time=0.3)
        self.play(*[f.animate.set_fill(col2[(f.u_index + f.v_index) % 2],
                                       opacity=0.95) for f in faces],
                  run_time=1.6)
        self.wait(0.9)

        col3 = [RED, YELLOW, GREEN]
        c2 = cap("(i + j) % 3", "三种颜色：换成沿对角线排的色带")
        self.add_fixed_in_frame_mobjects(c2)
        self.play(FadeOut(c1), FadeOut(labels), run_time=0.4)
        self.play(FadeIn(c2), run_time=0.3)
        self.play(*[f.animate.set_fill(col3[(f.u_index + f.v_index) % 3],
                                       opacity=0.95) for f in faces],
                  run_time=1.6)
        self.wait(1.0)
