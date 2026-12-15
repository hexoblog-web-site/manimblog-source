# -*- coding: utf-8 -*-
"""060 样稿支0：always_redraw 基础——随数值实时重绘的圆"""
from manim import *

CN = "STLiti"

def cn(txt, size=20, color=WHITE):
    return Text(txt, font=CN, font_size=size, color=color)

class RedrawBasic(Scene):
    def construct(self):
        title = cn("always_redraw：每帧重建", 28).to_edge(UP)
        t = ValueTracker(1.0)
        circle = always_redraw(lambda: Circle(radius=t.get_value(), color=BLUE).set_fill(BLUE, 0.3))
        label = always_redraw(lambda: cn("r = %.2f" % t.get_value(), 22, YELLOW).to_edge(DOWN))
        self.add(title, circle, label)
        self.play(t.animate.set_value(2.5), run_time=3)
        self.play(t.animate.set_value(1.0), run_time=3)
        self.wait(1.5)
