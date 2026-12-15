# -*- coding: utf-8 -*-
"""244 支 3：曲面变换动画 —— ValueTracker 驱动参数函数，球面渐变到圆环面。0.22.1 实跑。"""
import os

os.environ["PATH"] = r"D:\manim-tools\TinyTeX\TinyTeX\bin\windows" + os.pathsep + os.environ.get("PATH", "")

from manim import *

CN = "STLiti"
MONO = "Consolas"


class SurfaceMorph(ThreeDScene):
    """Surface 的顶点在构造时采样；要变形就用 always_redraw 按追踪值重建。"""

    def construct(self):
        self.set_camera_orientation(phi=66 * DEGREES, theta=-56 * DEGREES, zoom=0.95)

        header = VGroup(
            Text("曲面变换：", font=CN, font_size=28, color=BLUE_B),
            Text("ValueTracker + always_redraw", font=MONO, font_size=19, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.35)
        self.add_fixed_in_frame_mobjects(header)

        t = ValueTracker(0.0)

        def sphere(u, v):
            return np.array([
                1.7 * np.sin(v) * np.cos(u),
                1.7 * np.sin(v) * np.sin(u),
                1.7 * np.cos(v),
            ])

        def torus(u, v):
            R, r = 2.1, 0.75
            return np.array([
                (R + r * np.cos(v)) * np.cos(u),
                (R + r * np.cos(v)) * np.sin(u),
                r * np.sin(v),
            ])

        def morph(u, v):
            k = t.get_value()
            return (1 - k) * sphere(u, v) + k * torus(u, v)

        surface = always_redraw(lambda: Surface(
            morph, u_range=[0, 2 * PI], v_range=[0, 2 * PI],
            resolution=(20, 10),
            checkerboard_colors=[PURPLE_D, TEAL_D], fill_opacity=0.92,
            stroke_color=GREY_B, stroke_width=0.3,
        ))

        cap = VGroup(
            Text("追踪值 t：", font=CN, font_size=18, color=GOLD),
            Text("sphere → torus", font=MONO, font_size=18, color=GOLD),
        ).arrange(RIGHT, buff=0.08).to_edge(DOWN, buff=0.35)
        self.add_fixed_in_frame_mobjects(cap)

        self.add(surface)
        self.begin_ambient_camera_rotation(rate=0.3)
        self.play(t.animate.set_value(1.0), run_time=3.2)
        self.play(t.animate.set_value(0.0), run_time=3.2)
        self.stop_ambient_camera_rotation()
        self.wait(0.5)
