# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> CreateDashedLine

from manim import *

class CreateDashedLine(Scene):
    def construct(self):
        l = DashedLine([-2,1,0], [3,1,0], color=RED, dash_length=1, dashed_ratio=2)
        text = Text("任意类型的虚线").next_to(l,DOWN,buff=2)
        self.play(Create(l),Create(text))
        self.wait(2)
