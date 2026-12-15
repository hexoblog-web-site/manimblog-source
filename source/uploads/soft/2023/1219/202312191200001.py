# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> Demo

from manim import *
class Demo(ThreeDScene):
    def construct(self):
        axes = ThreeDAxes(y_length=8)
        circle = Circle(color=BLUE, radius=2)
        vg = VGroup(axes, circle)
        self.set_camera_orientation(phi=75 * DEGREES, theta=30 * DEGREES)
        self.play(Create(vg), run_time=2.0)
        self.wait(3.6)
