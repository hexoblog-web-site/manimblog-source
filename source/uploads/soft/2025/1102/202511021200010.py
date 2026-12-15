# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> CircleTangentLine

from manim import *

class CircleTangentLine(Scene):
    def construct(self):
        # 创建圆
        circle = Circle(radius=2, color=BLUE)        
        # 指定圆上的点（使用角度）
        angle = 45 * DEGREES  # 45度处的点
        point_on_circle = circle.point_at_angle(angle)        
        # 创建切线
        tangent = TangentLine(circle, alpha=angle/(2*PI), length=3, color=RED)        
        # 标记点
        dot = Dot(point_on_circle, color=YELLOW)        
        # 添加角度标签
        angle_label = MathTex(r"\theta = 45^\circ", font_size=24)
        angle_label.next_to(dot, UR, buff=0.1)        
        self.play(Create(circle), Create(tangent), Create(dot), Create(angle_label))
        self.wait(2)
