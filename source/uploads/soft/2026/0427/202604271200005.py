# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> BasicCoordinateSystemTwo

from manim import *

class BasicCoordinateSystemThree(Scene):
    def construct(self):
        # 创建坐标系
        axes = Axes(
            x_range=[-4, 4, 1],  # x轴范围：从-5到5，刻度间隔1
            y_range=[-3, 3, 1],  # y轴范围：从-4到4，刻度间隔1
            axis_config={"color": BLUE},
            x_length=8,
            y_length=6,
        )
        # 构造一条直线
        line_one = Line(np.array([-2,0,0]),np.array([0,2,0]))
        # 调整直线的长短
        line_one.scale(2)
        # 添加坐标轴标签
        x_label = axes.get_x_axis_label("x")
        y_label = axes.get_y_axis_label("y")
              
        # 动画演示
        self.play(Create(axes), Write(x_label), Write(y_label))
        self.wait(2)
        self.play(Create(line_one))
        self.wait(2)
