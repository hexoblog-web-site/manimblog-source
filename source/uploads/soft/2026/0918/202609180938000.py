# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> MultipleFonts

from manim import *

class MultipleFonts(Scene):
    def construct(self):
        chinese = Text("臂猿「黛比」帶著孩子", font="sans-serif")
        self.add(chinese)
