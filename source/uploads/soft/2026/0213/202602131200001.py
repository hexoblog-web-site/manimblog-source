# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *
square = Square(color=BLUE, fill_opacity=0.7)

class AutoDemo(Scene):
    def construct(self):
        sc = self
        # 传统方法
        self.play(Rotate(square, angle=PI/4))

        # 使用.animate语法
        self.play(square.animate.rotate(PI/4))
        self.wait(1)
