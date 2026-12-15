# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *
dot = Dot()
path = Dot()

class AutoDemo(Scene):
    def construct(self):
        sc = self
        # 反向运动
        self.play(MoveAlongPath(dot, path.reverse_direction()))
        # 或
        self.play(MoveAlongPath(dot, path, forward_direction=False))
        self.wait(1)
