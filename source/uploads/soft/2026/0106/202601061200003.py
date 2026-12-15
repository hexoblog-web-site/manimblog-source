# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> ThreeDSceneExampleArrow

from manim import *

class ThreeDSceneExampleArrow(ThreeDScene):
    def construct(self):
        axes = ThreeDAxes()
        arrow = Arrow3D(start=ORIGIN, end=RIGHT * 3, color=GREEN)
        self.add_fixed_orientation_mobjects(arrow)
        self.add(axes)
        self.set_camera_orientation(phi=75 * DEGREES, theta=30 * DEGREES)
        self.play(Create(arrow), run_time=1.5)
        self.play(axes.animate.rotate(PI / 3, axis=OUT), run_time=2)
        self.wait(1)
