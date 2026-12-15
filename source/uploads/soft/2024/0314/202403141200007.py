# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *

class AutoDemo(Scene):
    def construct(self):
        sc = self

        tex = MathTex("y", "=a", "x", "^2+b", "x", "+c")
        part = [p for p in tex.submobjects if p.tex_string == "^2+b"][0]
        print(tex.index_of_part(part))
        ## 输出结果
        # 3
        __auto_mobj = (print(tex.index_of_part(part)))
        if isinstance(__auto_mobj, Mobject):
            self.add(__auto_mobj)
        self.wait(1)
