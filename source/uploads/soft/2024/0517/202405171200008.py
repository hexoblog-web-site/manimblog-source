# -*- coding: utf-8 -*-
"""060 样稿支1：always_redraw vs add_updater 原地更新对比"""
from manim import *

CN = "STLiti"
def cn(txt, size=20, color=WHITE):
    return Text(txt, font=CN, font_size=size, color=color)

class RedrawVsUpdater(Scene):
    def construct(self):
        t = ValueTracker(1.0)
        # 左：always_redraw 每帧重建
        left = always_redraw(lambda: Circle(radius=t.get_value(), color=BLUE).move_to(LEFT*2.5))
        # 右：add_updater 原地改半径参数（用 RoundedRectangle 演示伸缩）
        right = Rectangle(width=2, height=2, color=YELLOW).move_to(RIGHT*2.5)
        right.add_updater(lambda m: m.set_width(t.get_value()*2))
        lbl1 = cn("always_redraw：重建", 20, BLUE).to_edge(UP).shift(LEFT*2.5)
        lbl2 = cn("add_updater：原地改", 20, YELLOW).to_edge(UP).shift(RIGHT*2.5)
        self.add(lbl1, lbl2, left, right)
        self.play(t.animate.set_value(1.8), run_time=2)
        self.play(t.animate.set_value(1.0), run_time=2)
        self.wait(1.5)
