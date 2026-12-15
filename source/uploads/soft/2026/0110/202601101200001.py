# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AnimatedCircleScene

from manim import *

class AnimatedCircleScene(Scene):
    def construct(self):
        circle = Circle(radius=1)
        boundary = AnimatedBoundary(
            circle,
            colors=[RED, YELLOW, GREEN],
            cycle_rate=2,
        )
        self.play(FadeIn(circle), Create(boundary))
        self.play(circle.animate.scale(2))
        self.wait(3)
