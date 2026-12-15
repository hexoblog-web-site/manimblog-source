# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *
import sympy as sp
x = sp.Symbol('x')
equation = sp.Eq(sp.sin(x), x / 2)
numerical_solution = sp.nsolve(equation, 1.8)

class AutoDemo(Scene):
    def construct(self):
        sc = self
        # 转换成普通浮点数
        x_intersection = float(numerical_solution)
        y_intersection = float(sp.sin(numerical_solution))
        print(f"交点坐标：({x_intersection:.6f}, {y_intersection:.6f})")
        # 输出：交点坐标：(1.895494, 0.947747)
        __auto_mobj = (print(f'交点坐标：({x_intersection:.6f}, {y_intersection:.6f})'))
        if isinstance(__auto_mobj, Mobject):
            self.add(__auto_mobj)
        self.wait(1)
