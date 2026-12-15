# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> TransformExample1

from manim import *

class TransformExample1(Scene):
    def construct(self):
        # 创建初始公式
        f1 = MathTex("a^2 + b^2 = c^2").shift(UP)
        # 创建目标公式
        f2 = MathTex(r"c = \sqrt{a^2 + b^2}").shift(DOWN)
        
        # 创建一个正方形
        square = Square(side_length=1, color=BLUE).shift(DOWN)
        # 创建一个圆形
        circle = Circle(radius=0.6).shift(UP)
        
        self.add(f1, square)
        self.wait()
        
        # 使用 Transform 将公式1变换为公式2,将正方形变换为圆形
        self.play(
            Transform(f1, f2, path_arc=PI),
            Transform(square, circle, path_arc=PI),
        )
        self.wait()
