# -*- coding: utf-8 -*-
"""244 支 2：网格与着色 —— resolution / checkerboard_colors / fill_opacity。0.22.1 实跑。"""
import os

os.environ["PATH"] = r"D:\manim-tools\TinyTeX\TinyTeX\bin\windows" + os.pathsep + os.environ.get("PATH", "")

from manim import *

CN = "STLiti"
MONO = "Consolas"


class GridShading(ThreeDScene):
    """棋盘格按 (u_index + v_index) % 颜色数 交替；resolution=(u,v) 决定面片数。"""

    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-52 * DEGREES, zoom=0.95)

        header = VGroup(
            Text("网格与着色：", font=CN, font_size=28, color=BLUE_B),
            Text("resolution + checkerboard_colors", font=MONO, font_size=19, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.35)
        self.add_fixed_in_frame_mobjects(header)

        def saddle(u, v):
            return np.array([u, v, (u * u - v * v) / 5.0])

        def surface(res, colors, opacity=0.95):
            return Surface(
                saddle, u_range=[-2.2, 2.2], v_range=[-2.2, 2.2],
                resolution=res, checkerboard_colors=colors,
                fill_opacity=opacity, stroke_color=GREY_B, stroke_width=0.3,
            )

        def cap(cn1, mono, cn2):
            return VGroup(
                Text(cn1, font=CN, font_size=18, color=GOLD),
                Text(mono, font=MONO, font_size=18, color=GOLD),
                Text(cn2, font=CN, font_size=18, color=GOLD),
            ).arrange(RIGHT, buff=0.06).to_edge(DOWN, buff=0.35)

        coarse = surface((10, 5), [RED, BLUE])
        c0 = cap("粗网格 ", "resolution=(10,5)", "：50 个面片，棱角明显")
        self.add_fixed_in_frame_mobjects(c0)
        self.play(Create(coarse), run_time=1.8)
        self.wait(0.9)

        fine = surface((30, 15), [TEAL_D, BLUE_E])
        self.play(Transform(coarse, fine), run_time=1.8)
        self.play(FadeOut(c0), run_time=0.35)
        c1 = cap("细网格 ", "resolution=(30,15)", "：450 个面片，过渡平滑")
        self.add_fixed_in_frame_mobjects(c1)
        self.play(FadeIn(c1), run_time=0.35)
        self.wait(0.9)

        plain = surface((30, 15), False, opacity=0.7)
        plain.set_fill(color=YELLOW, opacity=0.7)
        self.play(Transform(coarse, plain), run_time=1.6)
        self.play(FadeOut(c1), run_time=0.35)
        c2 = cap("关闭棋盘格 ", "checkerboard_colors=False", "：纯色填充")
        self.add_fixed_in_frame_mobjects(c2)
        self.play(FadeIn(c2), run_time=0.35)

        self.begin_ambient_camera_rotation(rate=0.26)
        self.wait(1.8)
        self.stop_ambient_camera_rotation()
        self.wait(0.4)
