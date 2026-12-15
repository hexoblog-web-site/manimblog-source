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
            include_outer_lines=True,
            row_labels=rows,
            col_labels=cols,
        )
        cell1 = t.get_cell(pos=(2, 2))
        cell2 = t.get_cell(pos=(3, 4))
        cell1.set_color(RED)
        cell2.set_color(BLUE)
        self.play(*[FadeIn(_o) for _o in [cell1, cell2]], run_time=1.0)
        t = Table(
            data,
            include_outer_lines=True,
            row_labels=rows,
            col_labels=cols,
        )
        _obj = t
        self.play(FadeIn(_obj), run_time=1.0)
        self.wait(3.00)
        self.wait(0.60)
