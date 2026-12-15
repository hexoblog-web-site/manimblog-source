# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> ThreeDAmbientCameraRotation

from manim import *


class ThreeDAmbientCameraRotation(ThreeDScene):
    def construct(self):
        axes = ThreeDAxes()
        cube = Cube(side_length=2.2, fill_opacity=0.35, fill_color=BLUE_E,
                    stroke_color=BLUE_B, stroke_width=1.5)
        self.set_camera_orientation(phi=70 * DEGREES, theta=-45 * DEGREES)
        self.play(*[FadeIn(_o) for _o in [axes, cube]], run_time=1.5)

        # 普通环绕：相机匀速绕 z 轴走一整圈，立方体的厚度始终看得见
        self.begin_ambient_camera_rotation(rate=0.55, about="theta")
        self.wait(7.0)
        self.stop_ambient_camera_rotation()

        self.wait(0.8)
