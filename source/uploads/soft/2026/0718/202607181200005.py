# -*- coding: utf-8 -*-
"""244 支 0：曲面基础 —— Surface(func, u_range, v_range) 生成圆环面。0.22.1 实跑。"""
import os

# Tex/LaTeX：脚本内 os.environ 前置 TinyTeX bin（必须在 import manim 前）
os.environ["PATH"] = r"D:\manim-tools\TinyTeX\TinyTeX\bin\windows" + os.pathsep + os.environ.get("PATH", "")

from manim import *

CN = "STLiti"
MONO = "Consolas"


class SurfaceBasics(ThreeDScene):
    """Surface 基础：把 (u,v) -> (x,y,z) 的参数函数采样成连续曲面网格。"""

    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-55 * DEGREES, zoom=0.95)

        header = VGroup(
            Text("参数曲面基础：", font=CN, font_size=28, color=BLUE_B),
            Text("Surface(func, u_range, v_range)", font=MONO, font_size=20, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.35)
        self.add_fixed_in_frame_mobjects(header)

        R, r = 2.6, 0.9

        def torus(u, v):
            return np.array([
                (R + r * np.cos(v)) * np.cos(u),
                (R + r * np.cos(v)) * np.sin(u),
                r * np.sin(v),
            ])

        surface = Surface(
            torus,
            u_range=[0, 2 * PI],
            v_range=[0, 2 * PI],
            resolution=(28, 14),
            checkerboard_colors=[TEAL_D, BLUE_E],
            fill_opacity=0.92,
            stroke_color=GREY_B,
            stroke_width=0.4,
        )

        formula = MathTex(
            r"x=(R+r\cos v)\cos u,\quad y=(R+r\cos v)\sin u,\quad z=r\sin v",
            font_size=26, color=YELLOW,
        ).to_corner(UL, buff=1.05)
        self.add_fixed_in_frame_mobjects(formula)

        cap = VGroup(
            Text("双参数 ", font=CN, font_size=19, color=GOLD),
            Text("u, v", font=MONO, font_size=19, color=GOLD),
            Text(" 扫出曲面；网格 ", font=CN, font_size=19, color=GOLD),
            Text("28×14", font=MONO, font_size=19, color=GOLD),
        ).arrange(RIGHT, buff=0.06).to_edge(DOWN, buff=0.35)
        self.add_fixed_in_frame_mobjects(cap)

        self.play(Create(surface), run_time=2.6)
        self.begin_ambient_camera_rotation(rate=0.32)
        self.wait(2.2)
        self.stop_ambient_camera_rotation()
        self.wait(0.4)
