# -*- coding: utf-8 -*-
"""CounterclockwiseTransform 默认 path_arc=+pi：圆沿逆时针弧线变成方块。"""
from manim import *
import numpy as np


def arc_trail(start, end, angle, color):
    fn = path_along_arc(angle)
    pts = [fn(np.array(start), np.array(end), a / 24) for a in range(25)]
    trail = VMobject(color=color, stroke_width=2.5, stroke_opacity=0.8)
    trail.set_points_smoothly(pts)
    return trail


class CounterVsLine(Scene):
    def construct(self):
        title = Text("CounterclockwiseTransform：path_arc = +π",
                     font_size=29)
        title.to_edge(UP, buff=0.35)

        def row(y, tag, angle, color):
            label = Text(tag, font="Consolas", font_size=20,
                         color=GREY_B).move_to([-5.4, y, 0])
            src = [2.0, y, 0]
            dst = [4.4, y, 0]
            dot = Circle(radius=0.32, color=BLUE, fill_color=BLUE,
                         fill_opacity=0.6).move_to(src)
            target = Square(side_length=0.66, color=YELLOW,
                            stroke_width=4).move_to(dst)
            return label, dot, target, arc_trail(src, dst, angle, color)

        lab1, dot1, tgt1, tr1 = row(1.5, "Counter     +π", PI, YELLOW)
        lab2, dot2, tgt2, tr2 = row(-1.5, "Transform    0", 0, GREY_B)
        self.add(title, lab1, lab2, tgt1, tgt2, tr1, tr2, dot1, dot2)
        note = Text("正弧度逆时针（向下弯），负弧度顺时针（向上弯）",
                    font_size=19, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.4)
        self.play(
            CounterclockwiseTransform(dot1, tgt1),
            Transform(dot2, tgt2),
            run_time=3.0,
        )
        self.wait(0.8)
