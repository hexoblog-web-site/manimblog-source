# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *
import sympy as sp

class AutoDemo(Scene):
    def construct(self):
        sc = self

        # 符号定义：t 为乙出发后经过的时间
        t = sp.symbols('t', positive=True)
        v1, v2 = 2, 5          # 速度
        s0 = 10                # 初始距离（甲在乙前面10米）

        # 甲的位置：先出发0秒（即同时出发），位置 = s0 + v1*t
        pos1 = s0 + v1 * t
        # 乙的位置：从0开始，位置 = v2*t
        pos2 = v2 * t

        # 相遇条件：位置相等
        eq = sp.Eq(pos1, pos2)
        solution = sp.solve(eq, t)
        # 输出: [10/3]
        __auto_mobj = solution
        if isinstance(__auto_mobj, Mobject):
            self.add(__auto_mobj)
        self.wait(1)
