# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> PainfulSSSDemo

from manim import *
import numpy as np

class PainfulSSSDemo(Scene):
    def construct(self):
        # 手动指定顶点坐标 —— 怎么知道这三个坐标能满足边长条件？
        A = np.array([0, 0, 0])  # 固定 A 在原点
        B = np.array([4, 0, 0])  # 固定 B 在 (4,0)，这样 AB=4
        # C 的位置？需要同时满足 AC=5, BC=3
        # 只能手动解方程：x²+y²=25, (x-4)²+y²=9
        # 手算得 x=4, y=3，于是 C=(4,3) —— 但这是直角三角形特例
        # 换一组边长又要重新手算，而且每次都要判断镜像解
        C = np.array([4, 3, 0])

        triangle = Polygon(A, B, C)
        self.add(triangle)
