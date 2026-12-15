# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *
from sympy import symbols, expand, factor, latex

class AutoDemo(Scene):
    def construct(self):
        sc = self

        x = symbols("x")

        # 原始表达式：因式形式
        expr_factored = (x + 2) * (x - 3)

        # 一键展开！
        expr_expanded = expand(expr_factored)
        print(expr_expanded)  # 输出：x**2 - x - 6

        # 再一键因式分解！
        expr_back = factor(expr_expanded)
        print(expr_back)  # 输出：(x - 3)*(x + 2)
        __auto_mobj = (print(expr_back))
        if isinstance(__auto_mobj, Mobject):
            self.add(__auto_mobj)
        self.wait(1)
