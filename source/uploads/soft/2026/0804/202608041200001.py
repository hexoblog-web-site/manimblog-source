# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *
from sympy import symbols, diff, limit
h = symbols('h')

class AutoDemo(Scene):
    def construct(self):
        sc = self

        # 定义符号变量
        x = symbols('x')

        # 定义我们的函数 f(x)
        f = x**3 - 2*x + 1

        # --- 核心操作 ---
        # 自动求导，得到 f'(x)
        f_prime = diff(f, x)
        print(f"导函数 f'(x) = {f_prime}") 
        # 输出: 导函数 f'(x) = 3*x**2 - 2

        # 在 x=1 处的导数值
        slope_at_1 = f_prime.subs(x, 1)
        print(f"x=1 处的瞬时变化率 (斜率) = {slope_at_1}")
        # 输出: x=1 处的瞬时变化率 (斜率) = 1

        # 用极限来验证割线斜率
        # 割线斜率表达式
        secant_slope_expr = (f.subs(x, 1+h) - f.subs(x, 1)) / h
        # 计算 h->0 时的极限
        limit_slope = limit(secant_slope_expr, h, 0)
        print(f"通过极限计算得到的斜率 = {limit_slope}")
        # 输出: 通过极限计算得到的斜率 = 1
        __auto_mobj = (print(f'通过极限计算得到的斜率 = {limit_slope}'))
        if isinstance(__auto_mobj, Mobject):
            self.add(__auto_mobj)
        self.add(Text("Manim 示例 · 导数切线怎么动态演示", font="Microsoft YaHei", font_size=48))
        self.wait(1)
