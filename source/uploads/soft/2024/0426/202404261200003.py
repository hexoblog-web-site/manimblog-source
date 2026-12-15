# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> Demo

from manim import *
data = [
    ["90", "100", "60"],
    ["66", "78", "83"],
]
class Demo(Scene):
    def construct(self):
        cols = [
            Text("小红"),
            Text("小华"),
            Text("小明"),
        ]
        rows = [Text("语文"), Text("数学")]
        t = Table(
            data,
            row_labels=rows,
            col_labels=cols,
        )
        lines = t.get_horizontal_lines()
        lines[0].set_color(RED)
        lines[1].set_color(BLUE)
        t = Table(
            data,
            row_labels=rows,
            col_labels=cols,
        )
        lines = t.get_vertical_lines()
        lines[0].set_color(RED)
        lines[1].set_color(BLUE)
        lines[2].set_color(YELLOW)
        _obj = t
        self.play(FadeIn(_obj), run_time=1.0)
        self.wait(3.00)
        self.wait(1.60)
