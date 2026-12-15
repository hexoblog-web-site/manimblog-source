# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> ThreeDIllusionReverseAndReset

from manim import *


class ThreeDIllusionReverseAndReset(ThreeDScene):
    def construct(self):
        axes = ThreeDAxes()
        # 半径标记：红色小点始终钉在圆的右端，用来证明圆本身没动过
        circle = Circle(radius=2.0, color=YELLOW).rotate(PI / 2, axis=RIGHT)
        dot = Dot(circle.point_from_proportion(0.0), color=RED)

        self.set_camera_orientation(phi=60 * DEGREES, theta=-30 * DEGREES)
        self.play(*[FadeIn(_o) for _o in [axes, circle, dot]], run_time=1.5)

        # rate 取负数：相机反向走，错觉旋转的"翻面"方向也跟着反过来
        self.begin_3dillusion_camera_rotation(rate=-2)
        self.wait(PI / 2)
        self.stop_3dillusion_camera_rotation()

        # 停转后把相机搬回原视角，圆和红点都还停在原地
        self.move_camera(phi=60 * DEGREES, theta=-30 * DEGREES, run_time=2.5)
        self.wait(1.2)
