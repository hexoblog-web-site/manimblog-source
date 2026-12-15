# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *
import sympy as sp
x = sp.Symbol('x')
equation = sp.Eq(sp.sin(x), x / 2)

class AutoDemo(Scene):
    def construct(self):
        sc = self
        # 数值求解 sin(x) = x/2
        # 初始猜测 1.8，因为从图像看交点大概在那个位置
        numerical_solution = sp.nsolve(equation, 1.8)
        print(numerical_solution)  # 输出 1.89549426703398
        print(type(numerical_solution))  # <class 'mpmath.ctx_mp_python.mpf'>
        __auto_mobj = (print(type(numerical_solution)))
        if isinstance(__auto_mobj, Mobject):
            self.add(__auto_mobj)
        self.wait(1)
