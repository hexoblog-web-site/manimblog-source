# -*- coding: utf-8 -*-
"""DrawBorderThenFill 把时间对半分：前半画边框，后半把填充补上。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


class BorderThenFill(Scene):
    def construct(self):
        title = cn("DrawBorderThenFill：一半时间画边，一半时间填色", 27)
        title.to_edge(UP, buff=0.4)
        sub = Text("integer_interpolate(0, 2, alpha) -> index, subalpha",
                   font="Consolas", font_size=16, color=GREY_B)
        sub.next_to(title, DOWN, buff=0.13)
        self.add(title, sub)

        bar_l = Line(LEFT * 3.4, RIGHT * 3.4, color=GREY_D, stroke_width=7)
        bar_l.shift(UP * 1.55)
        mid = Line(UP * 0.22, DOWN * 0.22, color=GREY_B, stroke_width=2)
        mid.move_to(bar_l.get_center())
        seg1 = cn("0 → 0.5", 16, TEAL).next_to(bar_l, UP, buff=0.16)
        seg1.shift(LEFT * 1.7)
        seg2 = Text("0.5 -> 1", font="Consolas", font_size=16, color=ORANGE)
        seg2.next_to(bar_l, UP, buff=0.16).shift(RIGHT * 1.7)
        lab1 = cn("只画边框", 16, TEAL).next_to(seg1, UP, buff=0.06)
        lab2 = cn("填充补上", 16, ORANGE).next_to(seg2, UP, buff=0.06)

        hexa = RegularPolygon(6, start_angle=PI / 6, color=TEAL,
                              stroke_width=4, fill_opacity=1,
                              fill_color=BLUE_E).scale(1.75)
        hexa.shift(DOWN * 0.75)

        t = ValueTracker(0)
        cur = always_redraw(lambda: Triangle(color=YELLOW, fill_opacity=1)
                            .scale(0.14)
                            .move_to(bar_l.point_from_proportion(t.get_value()))
                            .shift(DOWN * 0.26)
                            .rotate(PI))
        self.add(bar_l, mid, seg1, seg2, lab1, lab2, cur)

        tip = cn("游标走到中点时，边框刚好闭合，填充还是空的", 17, YELLOW)
        tip.to_edge(DOWN, buff=0.4)
        self.play(FadeIn(tip), run_time=0.4)
        self.play(t.animate.set_value(1),
                  DrawBorderThenFill(hexa, rate_func=linear),
                  run_time=3.2)
        self.wait(0.5)
        tip2 = cn("前半段 match_style 描边，后半段 interpolate 补填充",
                  17, YELLOW).to_edge(DOWN, buff=0.4)
        self.play(FadeOut(tip), run_time=0.25)
        self.play(FadeIn(tip2), run_time=0.3)
        self.wait(0.8)
