# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *

class AutoDemo(Scene):
    def construct(self):
        sc = self
        # 设置坐标系
        axes = Axes(
             x_range=[-3.5, 3.5, 1],
             y_range=[-1.5, 3.5, 1],
             axis_config={"color": BLUE},
             x_length=7,
             y_length=5,
        )

        # 添加坐标轴标签
        axes_labels = axes.get_axis_labels(x_label="x", y_label="y")
        __auto_mobj = axes_labels
        if isinstance(__auto_mobj, Mobject):
            self.add(__auto_mobj)
        self.wait(1)
