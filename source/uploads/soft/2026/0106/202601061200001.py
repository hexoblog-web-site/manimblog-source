# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> ThreeDSceneExampleText

from manim import *

class ThreeDSceneExampleText(ThreeDScene):
    def construct(self):
        """固定在相机帧中的文本"""
        # 创建3D坐标轴
        axes = ThreeDAxes()
        # 创建文本 - 固定在相机帧中，不会随3D旋转
        text = Text("固定的 文本内容", font_size=48, color=GREEN).to_corner(ORIGIN)
        self.add_fixed_in_frame_mobjects(text)
        self.play(Create(axes))  # 修正了括号
        self.wait()  
        # 设置相机视角
        self.set_camera_orientation(phi=75 * DEGREES, theta=30 * DEGREES)
        self.begin_3dillusion_camera_rotation(rate=0.5)
        self.wait(3)
        self.stop_3dillusion_camera_rotation()
