# -*- coding: utf-8 -*-
"""031 场景4：3D 场景——ThreeDScene.move_camera 改 phi/theta/zoom。"""
from manim import *
import numpy as np

CN = "STLiti"
MONO = "Consolas"


class View3D(ThreeDScene):
    def construct(self):
        self.camera.background_color = "#0d0d1a"

        title = VGroup(
            Text("相机视角控制 ⑤ 3D 场景", font=CN, font_size=30,
                 color=YELLOW, warn_missing_font=False),
            Text("ThreeDScene.move_camera", font=MONO, font_size=17,
                 color=WHITE, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.45).to_edge(UP, buff=0.3)
        sub = VGroup(
            Text("球体坐标始终没变，变的是 ", font=CN, font_size=16,
                 color=GREY_B, warn_missing_font=False),
            Text("phi / theta / zoom", font=MONO, font_size=16,
                 color=TEAL, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.06).next_to(title, DOWN, buff=0.12)
        note = VGroup(
            Text("实测签名：", font=CN, font_size=14, color=GREY_B, warn_missing_font=False),
            Text("move_camera(phi, theta, gamma, zoom, focal_distance, frame_center)",
                 font=MONO, font_size=13, color=GREEN, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.06).to_edge(DOWN, buff=0.3)
        self.add_fixed_in_frame_mobjects(title, sub, note)

        axes = ThreeDAxes()
        sphere = Surface(
            lambda u, v: np.array([
                1.3 * np.cos(u) * np.cos(v),
                1.3 * np.cos(u) * np.sin(v),
                1.3 * np.sin(u),
            ]),
            v_range=[0, TAU], u_range=[-PI / 2, PI / 2],
            checkerboard_colors=[BLUE_D, BLUE_E],
            resolution=(12, 24),
        )
        marker = Dot3D(point=[1.3, 0, 0], color=YELLOW, radius=0.1)
        self.play(FadeIn(axes), FadeIn(sphere), FadeIn(marker), run_time=0.8)

        self.move_camera(phi=75 * DEGREES, theta=30 * DEGREES, run_time=1.6)
        self.wait(0.4)
        self.move_camera(zoom=1.5, run_time=0.9)
        self.wait(0.4)
        self.move_camera(zoom=0.7, theta=110 * DEGREES, run_time=1.4)
        self.wait(0.8)
