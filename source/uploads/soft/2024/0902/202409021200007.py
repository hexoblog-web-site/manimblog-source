# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *
group = Dot()

class AutoDemo(Scene):
    def construct(self):
        sc = self
        self.play(*[FadeIn(obj) for obj in group],lag_ratio=0.1)  # 逐个淡入
        self.wait(1)
