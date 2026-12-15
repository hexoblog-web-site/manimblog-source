# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AddUpdaterDemo

from manim import *
class AddUpdaterDemo(Scene):
    def construct(self):
        title = Text("add_updater：每帧调用", font="STLiti", font_size=36).to_edge(UP)
        self.add(title)
        square = Square(side_length=1.5).to_edge(LEFT).shift(DOWN)
        label = DecimalNumber(num_decimal_places=2, font_size=36)
        label.add_updater(lambda d: d.set_value(square.get_center()[1]))
        label.add_updater(lambda d: d.next_to(square, RIGHT))
        self.add(square, label)
        self.play(square.animate.shift(UP * 2).set_fill(BLUE, opacity=0.6), run_time=2)
        self.wait(0.8)
        self.play(square.animate.to_edge(RIGHT), run_time=2)
        self.wait(1)
