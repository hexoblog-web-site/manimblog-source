# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *
from sympy import latex
from sympy import symbols, expand, factor, latex
x = symbols('x')
expr_factored = (x + 2) * (x - 3)
expr_expanded = expand(expr_factored)
symbols = Dot()

class AutoDemo(Scene):
    def construct(self):
        sc = self

        latex_code = latex(expr_expanded)
        print(latex_code)  # 输出：x^{2} - x - 6
        __auto_mobj = (print(latex_code))
        if isinstance(__auto_mobj, Mobject):
            self.add(__auto_mobj)
        self.wait(1)
