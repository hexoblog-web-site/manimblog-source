# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *
circle = Circle().move_to(LEFT)
text = Dot()

class AutoDemo(Scene):
    def construct(self):
        sc = self
        self.play(Create(circle), Write(text))  # 同时播放多个动画
        self.wait(1)
