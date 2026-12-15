# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *

class AutoDemo(Scene):
    def construct(self):
        sc = self
        center_point = ORIGIN
        center_dot = Dot(center_point, color=BLUE, radius=0.1)
        self.play(FadeIn(center_dot))
        self.wait(1)
