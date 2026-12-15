# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> DoubleArrowLine

from manim import *

class DoubleArrowLine(Scene):
    def construct(self):
        # 创建线
        line = Line([-2, 1, 0], [3, 1, 0], color=RED)        
        # 添加箭头
        line.add_tip()
        line.add_tip(at_start=True)
        text = Text("带双箭头的直线").next_to(line, DOWN, buff=2)           
        self.play(Create(line), Write(text))
        self.wait(2)
