# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *
import sympy as sp
s0 = 10
t = sp.symbols('t', positive=True)
pos2 = v2 * t
v1 = Dot()
v2 = Dot()

class AutoDemo(Scene):
    def construct(self):
        sc = self
        t_delay = 2  # 甲早出发2秒
        pos1 = s0 + v1 * (t + t_delay)   # 甲多走2秒
        eq = sp.Eq(pos1, pos2)
        try:
            solution = sp.solve(eq, t)
        except NotImplementedError:
            solution = "该方程 sympy 无解析解算法"
        # 输出: [14/3]
        __auto_mobj = solution
        if isinstance(__auto_mobj, Mobject):
            self.add(__auto_mobj)
        self.wait(1)
