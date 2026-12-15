# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> ThreeDSceneExamplesphere

from manim import *

class ThreeDSceneExamplesphere(ThreeDScene):
    def construct(self):
        """动态调整相机视角"""
        # 创建球体
        sphere = Sphere(radius=2, fill_color=RED, fill_opacity=0.7)        
        # 添加球体到场景
        self.play(Create(sphere))
        self.wait(2)        
        # 设置初始相机视角
        self.set_camera_orientation(phi=75 * DEGREES, theta=30 * DEGREES)
        self.wait(2)  # 短暂等待，让观众看到初始视角        
        # 动态移动相机到新视角
        self.move_camera(
            phi=30 * DEGREES,      # 垂直角度
            theta=120 * DEGREES,   # 水平角度
            run_time=3             # 动画持续3秒
        )        
        # 等待观察最终视角
        self.wait(3)
