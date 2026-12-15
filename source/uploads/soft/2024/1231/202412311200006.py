# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> InteractivePlot

from manim import *
class InteractivePlot(Scene):
    def construct(self):
        axes = Axes()
        graph = axes.plot(lambda x: np.exp(-x) * np.cos(x))
        
        # 添加坐标轴标签
        axes_labels = axes.get_axis_labels(x_label="x", y_label="f(x)")
        
        # 添加曲线标签
        graph_label = axes.get_graph_label(graph, label="e^{-x}cos(x)")
        
        self.add(axes, axes_labels, graph, graph_label)
