# -*- coding: utf-8 -*-
"""to_edge 贴屏幕边：默认 buff=0.5，且只改它对应的那一个轴。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


def readout(x, y, color=YELLOW):
    return mono("x = %+.2f\ny = %+.2f" % (x, y), 20, color)


class ToEdgeShift(Scene):
    def construct(self):
        border = Rectangle(width=config.frame_width - 0.08,
                           height=config.frame_height - 0.08,
                           color=GREY_B, stroke_width=2)
        title = cn("to_edge：贴边，默认留 0.5", 28).move_to([0, 3.5, 0])
        self.play(Create(border), run_time=0.5)
        self.play(FadeIn(title), run_time=0.4)

        sq = Square(side_length=1.6, color=BLUE)
        val = readout(0, 0, BLUE).move_to([4.6, 1.0, 0])
        self.play(Create(sq), FadeIn(val), run_time=0.6)

        c0 = cap("sq.to_edge(LEFT)", "方块贴到屏幕左边，离边默认留 0.5", BLUE)
        self.play(FadeIn(c0), run_time=0.3)
        self.play(sq.animate.to_edge(LEFT), run_time=0.9)
        self.play(Transform(val, readout(sq.get_center()[0],
                                         sq.get_center()[1], BLUE)
                            .move_to([4.6, 1.0, 0])), run_time=0.25)

        br = BraceBetweenPoints([-config.frame_width / 2, -1.5, 0],
                                [sq.get_left()[0], -1.5, 0], color=YELLOW)
        bl = mono("0.5", 17).next_to(br, UP, buff=0.08)
        self.play(Create(br), FadeIn(bl), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(br), FadeOut(bl), FadeOut(c0), run_time=0.3)

        c1 = cap("sq.shift(RIGHT * 2)", "shift 是相对量：从当前位置再挪 2", GREEN)
        self.play(FadeIn(c1), run_time=0.3)
        self.play(sq.animate.shift(RIGHT * 2), run_time=0.9)
        self.play(Transform(val, readout(sq.get_center()[0],
                                         sq.get_center()[1], GREEN)
                            .move_to([4.6, 1.0, 0])), run_time=0.25)
        self.wait(0.8)
        self.play(FadeOut(c1), run_time=0.3)

        c2 = cap("sq.to_edge(UP)", "贴顶边只改 y，x 保持不动", ORANGE)
        self.play(FadeIn(c2), run_time=0.3)
        self.play(sq.animate.to_edge(UP), run_time=1.0)
        self.play(Transform(val, readout(sq.get_center()[0],
                                         sq.get_center()[1], ORANGE)
                            .move_to([4.6, 1.0, 0])), run_time=0.25)
        self.wait(1.4)
        self.play(FadeOut(c2), run_time=0.3)

        c3 = cap("to_edge(LEFT): left x = -6.61",
                 "屏幕半宽 7.11 减掉默认 buff 0.5，正好是这个落点", TEAL_C)
        self.play(FadeIn(c3), run_time=0.4)
        self.wait(2.2)
