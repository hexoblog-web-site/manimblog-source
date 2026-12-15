# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> TransformCycle

from manim import *
import numpy as np
class TransformCycle(Scene):
    def construct(self):
        a = Circle()
        t1 = Square()
        t2 = Triangle()
        self.play(*[FadeIn(_o) for _o in [a]], run_time=1.0)
        self.wait()
        for t in [t1,t2]:
            self.play(Transform(a,t))
        self.wait(2.60)
