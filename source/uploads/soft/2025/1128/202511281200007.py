# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> CreateArrow

from manim import *

class CreateArrow(Scene):
    def construct(self):
        l = Arrow([-2,1,0], [3,1,0], color=RED, stroke_width=5)
        text = Text("带箭头的直线").next_to(l,DOWN,buff=2)
        self.play(Create(l),Create(text))
        self.wait(2)
