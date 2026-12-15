# -*- coding: utf-8 -*-
"""path_arc 可覆盖默认值：类名只是预设了弧度符号的简写。"""
from manim import *
import numpy as np


def arc_trail(start, end, angle, color):
    fn = path_along_arc(angle)
    pts = [fn(np.array(start), np.array(end), a / 24) for a in range(25)]
    trail = VMobject(color=color, stroke_width=2, stroke_opacity=0.7)
    trail.set_points_smoothly(pts)
    return trail


class ArcOverride(Scene):
    def construct(self):
        title = Text("path_arc 覆盖默认值：路径由弧度决定", font_size=29)
        title.to_edge(UP, buff=0.3)

        cases = [
            (2.0, "Clockwise  path_arc=+π", ClockwiseTransform, PI, YELLOW),
            (0.6, "Clockwise  path_arc=-π/2", ClockwiseTransform,
             -PI / 2, RED_B),
            (-0.8, "Counter    path_arc=-π", CounterclockwiseTransform,
             -PI, TEAL_B),
            (-2.2, "Transform  path_arc=+π/2", Transform, PI / 2, GREEN_B),
        ]
        anims = []
        for y, tag, cls, arc, color in cases:
            label = Text(tag, font="Consolas", font_size=17,
                         color=GREY_B).move_to([-5.3, y, 0])
            src = [1.5, y, 0]
            dst = [4.4, y, 0]
            dot = Circle(radius=0.26, color=BLUE, fill_color=BLUE,
                         fill_opacity=0.5).move_to(src)
            target = Square(side_length=0.54, color=color,
                            stroke_width=3).move_to(dst)
            self.add(label, target, arc_trail(src, dst, arc, color), dot)
            anims.append(cls(dot, target))

        note = Text("正值逆时针、负值顺时针，与用哪个类无关",
                    font_size=18, color=YELLOW).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(note), run_time=0.4)
        self.play(*anims, run_time=3.0)
        self.wait(0.8)
