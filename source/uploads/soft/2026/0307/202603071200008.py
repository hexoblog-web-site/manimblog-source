# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> ZoomedDemo

from manim import *
import numpy as np
def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)
def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)
class ZoomedDemo(ZoomedScene):
    def __init__(self):
        super().__init__(zoom_factor=0.35, zoomed_display_height=2.2,
                         zoomed_display_width=4)
    def construct(self):
        self.add(head("相机：局部放大显示", "ZoomedScene / activate_zooming"))
        dots = VGroup(*[Dot(radius=0.10, color=BLUE) for _ in range(12)])
        dots.arrange_in_grid(rows=3, cols=4, buff=0.8).shift(LEFT * 1.6)
        self.add(dots)
        frame = self.zoomed_camera.frame
        frame.move_to(dots[0]).set_color(YELLOW)
        self.play(Create(frame), run_time=1.0)
        self.activate_zooming()
        self.play(self.get_zoomed_display_pop_out_animation(), run_time=1.4)
        self.play(frame.animate.move_to(dots[7]), run_time=2.0)
        self.add(foot("放大框移到哪里，右上窗口就显示哪里的细节"))
        self.wait(1.4)
