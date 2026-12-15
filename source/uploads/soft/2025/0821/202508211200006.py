# -*- coding: utf-8 -*-
# move_camera 平滑切换相机视角
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> MoveCameraDemo

from manim import *

CN = "STLiti"


class MoveCameraDemo(ThreeDScene):
    def construct(self):
        title = Text("move_camera：平滑切换视角", font=CN, font_size=30).to_edge(UP)
        note = Text("相机在动，球不动 —— 观察经线如何转过来", font=CN,
                    font_size=20, color=YELLOW).to_edge(DOWN)
        self.add_fixed_in_frame_mobjects(title, note)

        self.set_camera_orientation(phi=75 * DEGREES, theta=30 * DEGREES)
        sphere = Sphere(radius=1.6, fill_color=RED, fill_opacity=0.65,
                        stroke_color=RED_B, stroke_width=1.2)
        axes = ThreeDAxes(x_length=6, y_length=6, z_length=4)
        self.add(axes, sphere)

        self.wait(0.6)
        self.move_camera(phi=45 * DEGREES, theta=-45 * DEGREES, run_time=2.8)
        self.wait(0.6)
        self.move_camera(phi=80 * DEGREES, theta=95 * DEGREES,
                         zoom=1.15, run_time=2.4)
        self.wait(0.8)
