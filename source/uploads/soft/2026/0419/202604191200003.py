# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *

class AutoDemo(Scene):
    def construct(self):
        sc = self
        axes = Axes(
             x_range=[-3.5, 3.5, 1],  # 总跨度7
             y_range=[-1.5, 3.5, 1],  # 总跨度5
             x_length=7,          # 比例 7/7 = 1
             y_length=5,          # 比例 5/5 = 1，单位长度相同！
             tips=False,
        )
        __auto_mobj = axes
        if isinstance(__auto_mobj, Mobject):
            self.add(__auto_mobj)
        self.wait(1)
