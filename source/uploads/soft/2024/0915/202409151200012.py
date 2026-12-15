# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *
A = LEFT * 3
B = RIGHT * 3
P = Dot(color=RED)
line_AB = Line(A, B, color=BLUE)

class AutoDemo(Scene):
    def construct(self):
        sc = self
        for i in range(3):  # 让下面的动画重复执行3次
            self.play(
                MoveAlongPath(P, line_AB),
                rate_func=there_and_back,
                run_time=6,
            )
        self.wait(1)
