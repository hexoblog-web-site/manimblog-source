# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *
axes = Axes()
x = ValueTracker(-2.5)
dot = always_redraw(lambda: Dot().move_to(axes.c2p(x.get_value(), x.get_value()**2-3)))

class AutoDemo(Scene):
    def construct(self):
        sc = self
        a = always_redraw(lambda: Text("A").move_to(axes.c2p(x.get_value(), x.get_value()**2-3)).next_to(dot, LEFT, buff=0.2))
        __auto_mobj = a
        if isinstance(__auto_mobj, Mobject):
            self.add(__auto_mobj)
        self.wait(1)
