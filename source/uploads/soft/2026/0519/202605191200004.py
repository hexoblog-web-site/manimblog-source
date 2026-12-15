# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> Z0120

from manim import *
import numpy as np
class Z0120(Scene):
    def construct(self):
        cursor = Rectangle(height=0.5, width=0.05, fill_color=WHITE, fill_opacity=1, stroke_width=0)
        wrong_code_line = Text("prtin('Hello, Manim!')", font='Monospace').scale(0.7)
        correct_part = Text('print', font='Monospace').scale(0.7).move_to(wrong_code_line[0:5], aligned_edge=LEFT)
        cursor.move_to(wrong_code_line.get_left() + LEFT * 0.1)
        self.play(TypeWithCursor(wrong_code_line, cursor, time_per_char=0.15))
        self.wait()
        self.play(UntypeWithCursor(wrong_code_line[0:5], cursor, time_per_char=0.1))
        self.wait()
        self.play(TypeWithCursor(correct_part, cursor, time_per_char=0.15))
        self.wait(0.5)
        self.wait(0.40)
