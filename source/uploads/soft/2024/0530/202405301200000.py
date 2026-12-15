# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> DotSignature

from manim import *
class DotSignature(Scene):
    """Dot 的完整参数签名（Manim CE 0.21）：
    Dot(point=ORIGIN, radius=0.08, stroke_width=0, fill_opacity=1.0, color=WHITE)
    前两个参数最常用：point 定位置，radius 定大小。
    """
    def construct(self):
        default_dot = Dot(color=WHITE).shift(2 * LEFT)
        bigger_dot = Dot(point=2 * RIGHT, radius=0.35, color=BLUE)
        self.add(default_dot, bigger_dot)
        self.wait(1)
