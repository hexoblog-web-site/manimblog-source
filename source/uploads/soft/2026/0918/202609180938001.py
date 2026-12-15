# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *
import manimpango

class AutoDemo(Scene):
    def construct(self):
        sc = self
        print(manimpango.list_fonts())
        __auto_mobj = (print(manimpango.list_fonts()))
        if isinstance(__auto_mobj, Mobject):
            self.add(__auto_mobj)
        self.add(Text("Manim 示例 · 中文、字体与公式排版", font="Microsoft YaHei", font_size=48))
        self.wait(1)
