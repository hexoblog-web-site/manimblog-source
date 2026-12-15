# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> RightAngleExample

from manim import *

class RightAngleExample(Scene):
    def construct(self):
        # 创建两条线段的端点
        A = LEFT * 2
        B = ORIGIN
        C = UP * 2
        
        # 创建两条线段
        line1 = Line(A, B)
        line2 = Line(B, C)
        
        # 创建直角（默认在B点处）
        right_angle = RightAngle(line1, line2, quadrant=(-1,1), color=RED)
        
        # 添加标签（可选，便于理解）
        dot_A = Dot(A, color=RED)
        dot_B = Dot(B, color=GREEN)
        dot_C = Dot(C, color=BLUE)
        
        label_A = Text("A", font_size=24).next_to(A, LEFT)
        label_B = Text("B", font_size=24).next_to(B, DOWN)
        label_C = Text("C", font_size=24).next_to(C, UP)
        
        # 添加到场景
        self.play(Create(line1), Create(line2), Create(right_angle))
        self.play(Create(dot_A),Create(dot_B),Create(dot_C))
        self.play(Create(label_A), Create(label_B), Create(label_C))
        self.wait()
