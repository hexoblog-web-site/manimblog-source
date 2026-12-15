# -*- coding: utf-8 -*-
"""顺、直、逆三条路径同台：同一对起终点，弧线方向由 path_arc 决定。"""
from manim import *
import numpy as np


def arc_trail(start, end, angle, color):
    fn = path_along_arc(angle)
    pts = [fn(np.array(start), np.array(end), a / 24) for a in range(25)]
    trail = VMobject(color=color, stroke_width=2.5, stroke_opacity=0.85)
    trail.set_points_smoothly(pts)
    return trail


class ThreePaths(Scene):
    def construct(self):
        title = Text("同一段位移，三种走法", font_size=32)
        title.to_edge(UP, buff=0.4)

        specs = [
            (2.0, "顺时针  -π", -PI, YELLOW, ClockwiseTransform),
            (0.0, "直线     0", 0, GREY_B, Transform),
            (-2.0, "逆时针  +π", PI, TEAL_B, CounterclockwiseTransform),
        ]
        anims = []
        for y, tag, arc, color, cls in specs:
            label = Text(tag, font_size=20, color=GREY_B).move_to(
                [-5.2, y, 0])
            src = [1.8, y, 0]
            dst = [4.6, y, 0]
            dot = Circle(radius=0.3, color=BLUE, fill_color=BLUE,
                         fill_opacity=0.6).move_to(src)
            target = Square(side_length=0.62, color=color,
                            stroke_width=4).move_to(dst)
            self.add(label, target, arc_trail(src, dst, arc, color), dot)
            anims.append(cls(dot, target))

        note = Text("虚线是点与点实际走过的轨迹",
                    font_size=19, color=YELLOW).to_edge(DOWN, buff=0.45)
        self.play(FadeIn(note), run_time=0.4)
        self.play(*anims, run_time=3.2)
        self.wait(0.9)
