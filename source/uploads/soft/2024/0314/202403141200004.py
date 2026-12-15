# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *

class AutoDemo(Scene):
    def construct(self):
        sc = self

        tex = MathTex(r"z=\sqrt{x^2+y^2}")
        print(f"{len(tex) =}")
        ## 输出结果：
        # len(tex) =1

        print(f"{tex.get_part_by_tex('x') = }")
        ## 输出结果：
        # tex.get_part_by_tex('x') = None
        __auto_mobj = (print(f"tex.get_part_by_tex('x') = {tex.get_part_by_tex('x')!r}"))
        if isinstance(__auto_mobj, Mobject):
            self.add(__auto_mobj)
        self.wait(1)
