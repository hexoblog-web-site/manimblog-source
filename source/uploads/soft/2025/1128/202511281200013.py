# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> CreateTangentLine

from manim import *

class CreateTangentLine(Scene):
    def construct(self):
        c = Circle()  # 创建圆
        t = TangentLine(c, alpha=1, length=2)  # 创建切线
        text = Text("圆的一条切线").next_to(c, DOWN, buff=0.5)
        self.play(Create(c), Create(t), Write(text))
        self.wait(2)
