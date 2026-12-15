# -*- coding: utf-8 -*-
# ambient 环绕相机绕轴旋转
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AmbientRotation

from manim import *

CN = "STLiti"


class AmbientRotation(ThreeDScene):
    def construct(self):
        title = Text("环绕：begin_ambient_camera_rotation", font=CN,
                     font_size=28).to_edge(UP)
        note = Text("about=theta：相机绕竖直轴走一整圈", font=CN,
                    font_size=20, color=YELLOW).to_edge(DOWN)
        self.add_fixed_in_frame_mobjects(title, note)

        self.set_camera_orientation(phi=72 * DEGREES, theta=-60 * DEGREES)
        axes = ThreeDAxes(x_length=6, y_length=6, z_length=4)
        cube = Cube(side_length=2.2, fill_opacity=0.4, fill_color=BLUE_E,
                    stroke_color=BLUE_B, stroke_width=1.5)
        self.add(axes, cube)

        self.begin_ambient_camera_rotation(rate=0.7, about="theta")
        self.wait(9.0)
        self.stop_ambient_camera_rotation()
        self.wait(0.5)
