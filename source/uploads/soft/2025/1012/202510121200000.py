# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *
t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
cn = Dot()
f = Dot()
g = Dot()
h = Dot()

class AutoDemo(Scene):
    def construct(self):
        sc = self
        x = f(t)
        y = g(t)
        z = h(t)
        __auto_mobj = z
        if isinstance(__auto_mobj, Mobject):
            self.add(__auto_mobj)
        self.wait(1)
