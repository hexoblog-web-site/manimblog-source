# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *

class AutoDemo(Scene):
    def construct(self):
        sc = self
        # 原始因式
        expr_origin = MathTex("(x + 2)(x - 3)")

        # 手动计算中间步骤（心算 or 草稿纸）
        # ... ...

        # 合并同类项
        expr_result = MathTex("x^2 - x - 6")

        # 然后动画切换切换...
        self.play(Transform(expr_origin, expr_result))
        self.wait(1)
