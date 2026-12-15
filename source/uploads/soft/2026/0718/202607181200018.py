# -*- coding: utf-8 -*-
"""244 支 4：综合 —— 波纹曲面 z=A·sin(2r)，振幅追踪 + 网格着色 + 固定公式 + 环绕相机。"""
import os

os.environ["PATH"] = r"D:\manim-tools\TinyTeX\TinyTeX\bin\windows" + os.pathsep + os.environ.get("PATH", "")

from manim import *

CN = "STLiti"
MONO = "Consolas"


class SurfaceWave(ThreeDScene):
    """把 u、v 当矩形定义域坐标，叠加振幅动画与相机环绕，收束全篇。"""

    def construct(self):
        self.set_camera_orientation(phi=62 * DEGREES, theta=-60 * DEGREES, zoom=0.95)

        header = VGroup(
            Text("综合：波纹参数曲面", font=CN, font_size=28, color=BLUE_B),
            Text("  z = A·sin(2√(x²+y²))", font=MONO, font_size=19, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.35)
        self.add_fixed_in_frame_mobjects(header)

        A = ValueTracker(0.45)

        def wave(u, v):
            rad = np.sqrt(u * u + v * v)
            return np.array([u, v, A.get_value() * np.sin(2.4 * rad)])

        surface = always_redraw(lambda: Surface(
            wave, u_range=[-2.6, 2.6], v_range=[-2.6, 2.6],
            resolution=(26, 13),
            checkerboard_colors=[BLUE_D, PURPLE_D], fill_opacity=0.9,
            stroke_color=GREY_B, stroke_width=0.3,
        ))

        formula = MathTex(
            r"r=\sqrt{x^2+y^2},\quad z=A\sin(2.4r)",
            font_size=26, color=YELLOW,
        ).to_corner(DL, buff=0.45)
        self.add_fixed_in_frame_mobjects(formula)

        cap = VGroup(
            Text("振幅 A：", font=CN, font_size=18, color=GOLD),
            Text("0.45 → 1.15", font=MONO, font_size=18, color=GOLD),
            Text("，棋盘格凸显波峰波谷", font=CN, font_size=18, color=GOLD),
        ).arrange(RIGHT, buff=0.06).to_edge(DOWN, buff=0.35)
        self.add_fixed_in_frame_mobjects(cap)

        self.play(Create(surface), run_time=2.0)
        self.begin_ambient_camera_rotation(rate=0.3)
        self.play(A.animate.set_value(1.15), run_time=3.0)
        self.play(A.animate.set_value(0.45), run_time=2.4)
        self.stop_ambient_camera_rotation()
        self.wait(0.5)
