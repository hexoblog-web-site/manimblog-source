# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> Z0034

from manim import *
import numpy as np
from numpy import array, pi, cos, sin
run_time = 1
data = [[1, 2], [3, 4]]
def dot(pos, **kwargs):
    return Dot(pos, **kwargs)
class Z0034(Scene):
    def construct(self):
        sc = self
        self.play(*[FadeIn(_o) for _o in [Text('manim', font_size=20)]], run_time=1.0)
        self.play(*[FadeIn(_o) for _o in [Text('数', font_size=30)]], run_time=1.0)
        self.play(*[FadeIn(_o) for _o in [Text('学', font_size=40)]], run_time=1.0)
        self.play(*[FadeIn(_o) for _o in [Text('之', font_size=50)]], run_time=1.0)
        self.play(*[FadeIn(_o) for _o in [Text('旅', font_size=60)]], run_time=1.0)
        self.wait(0.5)
        self.wait(0.40)
