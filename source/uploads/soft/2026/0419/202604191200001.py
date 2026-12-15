# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> PiecewiseFunctionPlot

from manim import *
import numpy as np

class PiecewiseFunctionPlot(Scene):
    def construct(self):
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
        
        # 定义分段函数
        # f(x) = x², x < 0
        # f(x) = 1, x = 0
        # f(x) = 2x + 1, x > 0
        def piecewise_func(x):
            if x < 0:
                return x**2
            elif x == 0:
                return 1
            else:
                return 2*x + 1
        
        # 绘制第一段：x < 0 的部分 (x²)
        graph1 = axes.plot(lambda x: x**2, x_range=[-1.5, 0], color=RED)
        # 空心圆点表示开区间
        dot_open = Dot(axes.c2p(0, 0), color=RED, radius=0.08)
        dot_open.set_fill(opacity=0)  # 空心
        
        # 绘制第二段：x > 0 的部分 (2x+1)
        graph2 = axes.plot(lambda x: 2*x + 1, x_range=[0, 1], color=GREEN)
        # 实心圆点表示闭区间
        dot_closed = Dot(axes.c2p(0, 1), color=GREEN, radius=0.08)
        
        # 特殊点：x=0 时的函数值
        special_point = Dot(axes.c2p(0, 1), color=YELLOW, radius=0.1)
        
        # 添加函数表达式标签
        func_label1 = MathTex("f(x) = x^2,\\ x < 0", color=RED).scale(0.8)
        func_label1.next_to(axes.c2p(-2, 2.25), LEFT,buff=0.5)
        
        func_label2 = MathTex("f(x) = 2x + 1,\\ x > 0", color=GREEN).scale(0.8)
        func_label2.next_to(axes.c2p(1, 3), RIGHT)
        
        special_label = MathTex("f(0) = 1", color=YELLOW).scale(0.8)
        special_label.next_to(axes.c2p(0, 1), UP)
        
        # 添加动画
        self.play(Create(axes), Write(axes_labels))
        self.wait(0.5)
        
        # 绘制第一段函数
        self.play(Create(graph1), run_time=2)
        self.play(FadeIn(dot_open))
        self.play(Write(func_label1))
        self.wait(0.5)
        
        # 绘制特殊点
        self.play(FadeIn(special_point))
        self.play(Write(special_label))
        self.wait(0.5)
        
        # 绘制第二段函数
        self.play(Create(graph2), run_time=2)
        self.play(FadeIn(dot_closed))
        self.play(Write(func_label2))
        self.wait(1)
        
        # 添加标题
        title = Text("分段函数示例", font_size=36, color=WHITE)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(2)
