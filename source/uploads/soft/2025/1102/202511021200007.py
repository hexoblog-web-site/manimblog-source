# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> CircleTangentLineUp

from manim import *

class CircleTangentLineUp(Scene):
    def construct(self):
        circle = Circle(
            radius=3,
            color=(BLUE),
            fill_opacity=0.5
        )
        line = TangentLine(
            vmob=circle,
            alpha=0.25,
            length=4
        )
        self.play(Write(circle))
        self.play(Write(line))
        self.wait()
