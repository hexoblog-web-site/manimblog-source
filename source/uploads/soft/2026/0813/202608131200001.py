# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *
import sympy as sp

class AutoDemo(Scene):
    def construct(self):
        sc = self

        # 定义符号变量
        x = sp.Symbol('x')

        # 定义方程 sin(x) = x/2
        equation = sp.Eq(sp.sin(x), x/2)

        # 尝试求解（对于超越方程，可能返回未求值的形式）
        try:
            symbolic_solutions = sp.solve(equation, x)
        except NotImplementedError:
            symbolic_solutions = "该方程 sympy 无解析解算法"
        print(symbolic_solutions)  # 因为没有解析解，返回空列表或用数值表示

        # 使用 solveset 可以更好地处理这类方程
        try:
            solution_set = sp.solveset(equation, x, domain=sp.S.Reals)
        except NotImplementedError:
            solution_set = "该方程 sympy 无解析解算法"
        print(solution_set)  # 返回一个包含数值解的条件集合
        __auto_mobj = (print(solution_set))
        if isinstance(__auto_mobj, Mobject):
            self.add(__auto_mobj)
        self.add(Text("Manim 示例 · 曲线交点怎么自动求", font="Microsoft YaHei", font_size=48))
        self.wait(1)
