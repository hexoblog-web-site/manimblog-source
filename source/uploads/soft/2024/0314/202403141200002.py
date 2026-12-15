# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *

class AutoDemo(Scene):
    def construct(self):
        sc = self

        tex = MathTex("c", ">", "a", ">", "b")
        for p in tex.submobjects:
            print(p.tex_string)
        ## 输出结果：
        # c
        # >
        # a
        # >
        # b
        self.wait(1)
