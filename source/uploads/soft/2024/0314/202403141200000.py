# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *

class AutoDemo(Scene):
    def construct(self):
        sc = self

        tex = MathTex("z", "=", r"\sqrt{", "x", "^2 + ", "y", "^2}")
        tex.set_color_by_tex("x", RED)
        tex.set_color_by_tex("y", GREEN)
        tex.set_color_by_tex("z", BLUE)
        __auto_mobj = (tex.set_color_by_tex('z', BLUE))
        if isinstance(__auto_mobj, Mobject):
            self.add(__auto_mobj)
        self.wait(1)
