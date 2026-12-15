# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> NumberLineComplete

from manim import *

class NumberLineComplete(Scene):
    def construct(self):
        # 完整参数示例
        number_line = NumberLine(
            x_range=[-3.5, 3.5, 1],      # 范围：从-3到3，间隔1
            length=8,                # 长度：8个单位
            include_numbers=True,    # 显示数字
            include_ticks=True,      # 显示刻度
            label_direction=DOWN,    # 数字方向
            color=BLUE,              # 颜色
            stroke_width=3           # 线宽
        ).add_tip()  # 添加箭头        
        text = Text("完整参数数轴").next_to(number_line, DOWN,buff=2)        
        self.play(Create(number_line), Write(text))
        self.wait(2)
