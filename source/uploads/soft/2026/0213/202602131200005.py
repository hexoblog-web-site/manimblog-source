# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AnimateVsRotate

from manim import *
class AnimateVsRotate(Scene):
    def construct(self):
        left = Square(color=BLUE, fill_opacity=0.7).shift(LEFT * 2)
        right = Square(color=BLUE, fill_opacity=0.7).shift(RIGHT * 2)
        self.play(Create(left), Create(right))
        self.play(
            left.animate.rotate(PI),
            Rotate(right, angle=PI, axis=OUT),
            run_time=2
        )
        self.wait(1)
