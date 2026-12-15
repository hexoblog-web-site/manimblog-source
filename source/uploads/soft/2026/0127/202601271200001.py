# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> TransformExample2

from manim import *

class TransformExample2(Scene):
    def construct(self):
        # 创建两个相同的正方形作为原对象
        s1 = Square().shift(LEFT * 1.5)
        s2 = Square().shift(RIGHT * 1.5)
        
        # 创建两个圆形作为目标对象
        c1 = Circle().shift(LEFT * 1.5)
        c2 = Circle().shift(RIGHT * 1.5)
        
        t1 = Triangle().shift(LEFT * 1.5)
        t2 = Triangle().shift(RIGHT * 1.5)
        
        # 添加原对象到场景中
        self.add(s1, s2)
        self.wait()
        
        # 添加标题用于区分两种变换
        title1 = Text("TransformFrom Copy", font_size=25).next_to(s1, UP)
        title2 = Text("Replacement Transform", font_size=25).next_to(s2, DOWN)
        self.add(title1, title2)
        self.wait()
        
        # 使用 TransformFromCopy 对左边的图形进行变换
        # 使用 ReplacementTransform 对右边的图形进行变换
        self.play(
            TransformFromCopy(s1, c1),
            ReplacementTransform(s2, c2),
        )
        self.wait()
        
        self.play(
            TransformFromCopy(c1, t1),
            ReplacementTransform(c2, t2),
        )
        self.wait()
