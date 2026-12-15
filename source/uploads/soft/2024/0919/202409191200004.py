# -*- coding: utf-8 -*-
"""01 复数平面的网格与坐标轴：ComplexPlane 是带复数语义的 NumberPlane。"""
from manim import *


def cn(txt, size=24, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=22, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


class ComplexPlaneGrid(Scene):
    """3.1 网格与坐标轴：add_coordinates() 返回 self，可链式；要在 FadeIn 前调用。"""

    def construct(self):
        title = cn("01 复数平面的网格与坐标轴", 34, RED).to_edge(UP, buff=0.3)
        rule = Line(LEFT * 6.6, RIGHT * 6.6, color=BLUE_B,
                    stroke_width=3).next_to(title, DOWN, buff=0.14)
        plane = ComplexPlane(
            x_range=[-6, 6, 1], y_range=[-4, 4, 1],
            x_length=8.4, y_length=5.6,
            background_line_style={"stroke_color": BLUE_D,
                                   "stroke_width": 1.6,
                                   "stroke_opacity": 1},
        ).add_coordinates()
        re_lab = cn("实轴 Re", 22, ORANGE).next_to(plane.n2p(6), RIGHT, buff=0.45)
        im_lab = cn("虚轴 Im", 22, ORANGE).next_to(plane.n2p(4j), RIGHT, buff=0.35)
        note1 = cn("横轴放实部、纵轴放虚部，平面上每个点对应唯一一个复数",
                   22, GREY_B).to_edge(DOWN, buff=0.22)
        note2 = mono("ComplexPlane(...).add_coordinates()", 22, YELLOW)
        note2.to_edge(DOWN, buff=0.22)
        self.play(FadeIn(title), FadeIn(rule), run_time=0.7)
        self.play(FadeIn(plane), run_time=1.8)
        self.play(FadeIn(re_lab), FadeIn(im_lab), run_time=0.6)
        self.play(FadeIn(note1), run_time=0.6)
        self.wait(3.0)
        self.play(FadeOut(note1), run_time=0.4)
        self.play(FadeIn(note2), run_time=0.5)
        self.wait(2.4)
