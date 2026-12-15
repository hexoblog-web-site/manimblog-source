# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> ThreeDSceneExampleCube

from manim import *

class ThreeDSceneExampleCube(ThreeDScene):
    def construct(self):
        """旋转的立方体"""
        # 创建立方体
        cube = Cube(side_length=2, fill_color=BLUE, fill_opacity=0.7)        
        # 设置相机初始角度
        self.set_camera_orientation(phi=75 * DEGREES, theta=30 * DEGREES)        
        # 将立方体添加到场景
        self.play(Create(cube))        
        # 开始相机旋转（产生3D幻觉）
        self.begin_3dillusion_camera_rotation(rate=0.1)        
        # 让立方体绕RIGHT轴旋转
        self.play(Rotate(cube, axis=RIGHT, angle=2 * PI), run_time=5)        
        # 停止相机旋转
        self.stop_3dillusion_camera_rotation()        
        # 等待一会儿
        self.wait()
