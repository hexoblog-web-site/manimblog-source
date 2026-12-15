# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> TangentToCircle

from manim import *
import numpy as np

class TangentToCircle(Scene):
    def construct(self):
        # 创建所有元素
        circle = Circle(radius=5, color=BLUE)
        angle = np.arctan2(4, 3)
        tangent = TangentLine(circle, alpha=angle/(2*PI), length=10, color=RED)
        point = Dot([3, 4, 0], color=GREEN)
        label = MathTex("P(3,4)", color=GREEN).next_to(point, UP)
        
        # 方法1：使用VGroup缩放所有元素
        group = VGroup(circle, tangent, point, label)
        group.scale(0.5)  # 缩小为1/2
        
        # 动画
        self.play(Create(circle))
        self.play(FadeIn(point), Write(label))
        self.play(Create(tangent))
        self.wait()
