# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *
import sympy as sp
x = sp.Symbol('x')

class AutoDemo(Scene):
    def construct(self):
        sc = self
        # 有解析解的例子：x^2 - 5x + 6 = 0
        equation_quad = sp.Eq(x**2 - 5*x + 6, 0)
        exact_roots = sp.solve(equation_quad, x)
        print(exact_roots)  # 输出 [2, 3] —— 精确解！
        __auto_mobj = (print(exact_roots))
        if isinstance(__auto_mobj, Mobject):
            self.add(__auto_mobj)
        self.wait(1)
