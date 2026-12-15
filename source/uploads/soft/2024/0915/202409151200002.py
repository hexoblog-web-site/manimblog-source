# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *

class AutoDemo(Scene):
    def construct(self):
        sc = self
        circle = Circle()
        label = Text("圆形")
        label.add_updater(lambda m: m.next_to(circle, RIGHT))
        __auto_mobj = (label.add_updater(lambda m: m.next_to(circle, RIGHT)))
        if isinstance(__auto_mobj, Mobject):
            self.add(__auto_mobj)
        self.wait(1)
