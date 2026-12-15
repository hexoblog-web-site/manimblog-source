# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> DotOnGraph

from manim import *

class DotOnGraph(Scene):
   def construct(self):
        # 定义一个坐标系   
        axes = Axes()
        self.play(Create(axes))
        self.wait(2)

        # 定义一个二次函数
        graph = axes.plot(lambda x: x**2-3, color=BLUE)
        self.play(Create(graph))
        self.wait(2)

        # 定义一个随 x 改变而移动的 Dot
        x = ValueTracker(-2.5)
        dot = always_redraw(lambda: Dot().move_to(axes.c2p(x.get_value(), x.get_value()**2-3)))
        self.play(Create(dot))
        self.wait(2)

        self.play(x.animate.set_value(2), run_time=4)
        self.wait()
