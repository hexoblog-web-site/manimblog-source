# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *

class AutoDemo(Scene):
    def construct(self):
        sc = self
        def construct(self):
            self.next_section()
            # this section doesn't have any animations and will be removed
            # but no error will be thrown
            # feel free to tend your flock of empty sections if you so desire
            self.add(Circle())
            self.next_section()
        self.wait(1)
