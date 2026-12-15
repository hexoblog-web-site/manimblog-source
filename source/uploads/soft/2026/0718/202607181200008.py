# -*- coding: utf-8 -*-
"""244 支 1：参数范围 —— u_range / v_range 决定曲面扫过的区域。0.22.1 实跑。"""
import os

os.environ["PATH"] = r"D:\manim-tools\TinyTeX\TinyTeX\bin\windows" + os.pathsep + os.environ.get("PATH", "")

from manim import *

CN = "STLiti"
MONO = "Consolas"


class ParamRange(ThreeDScene):
    """v_range 控制绕轴一圈/半圈，u_range 控制极角上限：同一函数切出不同曲面片。"""

    def construct(self):
        self.set_camera_orientation(phi=70 * DEGREES, theta=-58 * DEGREES, zoom=0.92)

        header = VGroup(
            Text("参数范围：", font=CN, font_size=28, color=BLUE_B),
            Text("u_range / v_range", font=MONO, font_size=21, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.35)
        self.add_fixed_in_frame_mobjects(header)

        def sphere(u, v):
            return np.array([
                np.sin(u) * np.cos(v),
                np.sin(u) * np.sin(v),
                np.cos(u),
            ]) * 1.9

        def make(ur, vr):
            return Surface(
                sphere, u_range=ur, v_range=vr, resolution=(20, 10),
                checkerboard_colors=[BLUE_D, TEAL_D], fill_opacity=0.92,
                stroke_color=GREY_B, stroke_width=0.35,
            )

        def cap(cn1, mono, cn2):
            return VGroup(
                Text(cn1, font=CN, font_size=19, color=GOLD),
                Text(mono, font=MONO, font_size=19, color=GOLD),
                Text(cn2, font=CN, font_size=19, color=GOLD),
            ).arrange(RIGHT, buff=0.07).to_edge(DOWN, buff=0.35)

        full = make([0, PI], [0, 2 * PI])
        c0 = cap("v_range=", "[0, 2π]", "：绕轴一整圈 → 完整球面")
        self.add_fixed_in_frame_mobjects(c0)
        self.play(Create(full), run_time=2.0)
        self.wait(1.0)

        half = make([0, PI], [0, PI])
        self.play(Transform(full, half), run_time=2.0)
        self.play(FadeOut(c0), run_time=0.35)
        c1 = cap("v_range=", "[0, π]", "：只扫半圈 → 半个球面")
        self.add_fixed_in_frame_mobjects(c1)
        self.play(FadeIn(c1), run_time=0.35)
        self.wait(1.0)

        dome = make([0, PI / 2], [0, 2 * PI])
        self.play(Transform(full, dome), run_time=2.0)
        self.play(FadeOut(c1), run_time=0.35)
        c2 = cap("u_range=", "[0, π/2]", "：极角到顶 → 上半球冠")
        self.add_fixed_in_frame_mobjects(c2)
        self.play(FadeIn(c2), run_time=0.35)

        self.begin_ambient_camera_rotation(rate=0.28)
        self.wait(1.8)
        self.stop_ambient_camera_rotation()
        self.wait(0.4)
