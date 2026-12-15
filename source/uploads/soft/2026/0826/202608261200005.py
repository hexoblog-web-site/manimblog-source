# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *
import sympy as sp

class AutoDemo(Scene):
    def construct(self):
        sc = self

        x, y = sp.symbols('x y')
        k, b = sp.symbols('k b')
        expr = k * x + b  # y = kx + b

        # 示例：取 k=2, b=1，x 范围 [-5, 5]，y 范围 [-5, 5]
        x_min, x_max = -5, 5
        y_min, y_max = -5, 5

        # 1. 求与坐标轴的交点
        x_intercept = sp.solve(expr.subs({k: 2, b: 1}), x)  # 令 y=0
        # x_intercept = [-1/2]  即 (-0.5, 0)
        y_intercept = expr.subs({k: 2, b: 1, x: 0})         # 令 x=0
        # y_intercept = 1  即 (0, 1)

        # 2. 自动求边框端点：解直线与 x=x_min, x=x_max, y=y_min, y=y_max 的交点，
        #    保留落在矩形范围且是“极值方向”的两个点
        points_on_border = []
        for x_val in (x_min, x_max):
            y_val = expr.subs({k: 2, b: 1, x: x_val})
            if y_min <= y_val <= y_max:
                points_on_border.append((x_val, y_val))
        for y_val in (y_min, y_max):
            sol_x = sp.solve(expr.subs({k: 2, b: 1}) - y_val, x)
            for x_sol in sol_x:
                if x_min <= x_sol <= x_max:
                    points_on_border.append((x_sol, y_val))
        # 取两个端点（按 x 排序即可）
        points_on_border = sorted(points_on_border, key=lambda p: p[0])
        endpoints = [points_on_border[0], points_on_border[-1]]

        # 3. 判断平行：比较化简后的系数（注意避免浮点精度问题）
        k1, k2 = sp.sympify('2'), sp.sympify('-0.5')
        parallel = sp.simplify(k1 - k2) == 0  # 完全相等才平行
        __auto_mobj = parallel
        if isinstance(__auto_mobj, Mobject):
            self.add(__auto_mobj)
        self.wait(1)
