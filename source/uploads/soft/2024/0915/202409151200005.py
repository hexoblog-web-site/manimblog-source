# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *
dot = Dot()

class AutoDemo(Scene):
    def construct(self):
        sc = self
        # 三角形路径
        triangle_path = Polygon(LEFT, UP, RIGHT)
        self.play(MoveAlongPath(dot, triangle_path), run_time=3)
        self.wait(1)
