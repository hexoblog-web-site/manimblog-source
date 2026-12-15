# -*- coding: utf-8 -*-
# 3dillusion 错觉式相机摆动
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> IllusionRotation

from manim import *

CN = "STLiti"


class IllusionRotation(ThreeDScene):
    def construct(self):
        title = Text("错觉旋转：3dillusion", font=CN, font_size=30).to_edge(UP)
        note = Text("不是绕圈：theta 只在 origin 附近摆动 ±0.2 弧度", font=CN,
                    font_size=19, color=YELLOW).to_edge(DOWN)
        self.add_fixed_in_frame_mobjects(title, note)

        self.set_camera_orientation(phi=70 * DEGREES, theta=35 * DEGREES)
        axes = ThreeDAxes(x_length=5.5, y_length=5.5, z_length=3.5)
        cube = Cube(side_length=2.0, fill_opacity=0.4, fill_color=TEAL_E,
                    stroke_color=TEAL_B, stroke_width=1.5)
        self.add(axes, cube)

        # theta = origin + 0.2 sin(t), phi = origin + 0.1 cos(t) - 0.1
        # rate 控制摆动快慢，不是环绕速度。
        self.begin_3dillusion_camera_rotation(rate=1.1)
        self.wait(7.5)
        self.stop_3dillusion_camera_rotation()
        self.wait(0.5)
