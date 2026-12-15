# -*- coding: utf-8 -*-
"""quadrant 决定锚在哪一侧，other_angle 决定取哪个角。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class Quadrants(Scene):
    def cell(self, pos, quad, other=False, color=YELLOW):
        l1 = Line(pos, pos + RIGHT * 2.4, color=BLUE_B, stroke_width=3)
        l2 = Line(pos, pos + RIGHT * 1.5 + UP * 1.7, color=TEAL,
                  stroke_width=3)
        arc = Angle(l1, l2, radius=0.52, quadrant=quad, other_angle=other,
                    color=color, stroke_width=4)
        txt = mono(str(quad), 16, GREY_C).move_to(pos + RIGHT * 1.3 + DOWN * 0.32)
        return VGroup(l1, l2, arc, txt)

    def construct(self):
        title = cn("弧落在哪一侧，由 quadrant 指定", 26).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.5)
        quads = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
        cells = VGroup(*[self.cell(np.array([-4.6 + (i % 2) * 4.4,
                                             1.6 - (i // 2) * 3.1, 0]), q)
                         for i, q in enumerate(quads)])
        cells.shift(RIGHT * 0.5)
        self.play(LaggedStart(*[FadeIn(c) for c in cells], lag_ratio=0.25),
                  run_time=2.2)
        c1 = cap("quadrant=(a, b)", "a 取 1 锚线 1 的终点，-1 锚起点；b 同理管线 2")
        self.play(FadeIn(c1), run_time=0.4)
        self.wait(1.4)

        self.play(FadeOut(c1), run_time=0.3)
        reflex = Angle(cells[0][0], cells[0][1], radius=0.52, quadrant=(1, 1),
                       other_angle=True, color=ORANGE, stroke_width=4)
        c2 = cap("other_angle=True", "同一个角换成互补方向，弧绕到外面去")
        self.play(FadeOut(cells[0][2]), FadeIn(reflex), FadeIn(c2), run_time=1.2)
        self.wait(1.4)

        self.play(FadeOut(c2), run_time=0.3)
        c3 = cap("Angle.get_value(degrees=True)", "两个值相差 360°，弧度上就是 2π")
        val1 = Angle(cells[0][0], cells[0][1], radius=0.62).get_value(True)
        val2 = Angle(cells[0][0], cells[0][1], radius=0.62,
                     other_angle=True).get_value(True)
        read = VGroup(
            mono("%.1f°" % val1, 27, ORANGE),
            mono("%.1f°" % val2, 27, ORANGE),
            cn("相差 360°", 15, GREY_B),
        ).arrange(DOWN, buff=0.22).move_to(RIGHT * 4.6 + UP * 0.2)
        self.play(FadeIn(c3), FadeIn(read), run_time=0.6)
        self.wait(1.8)
