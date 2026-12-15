# -*- coding: utf-8 -*-
"""Create 沿路径按比例露出；lag_ratio 管子对象排队的疏密；Uncreate 反向。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


class CreateBasic(Scene):
    def construct(self):
        title = cn("Create 沿路径逐点露出，不是瞬间出现", 28).to_edge(UP, buff=0.4)
        sub = Text("ShowPartial -> pointwise_become_partial(0, alpha)",
                   font="Consolas", font_size=17, color=GREY_B)
        sub.next_to(title, DOWN, buff=0.14)
        self.add(title, sub)

        sq = Square(side_length=2.9, color=BLUE, stroke_width=5).shift(LEFT * 3.4)
        lb1 = cn("单条路径", 18, BLUE).next_to(sq, DOWN, buff=0.42)

        edges = VGroup(
            Line(UP + LEFT, UP + RIGHT, color=RED, stroke_width=5),
            Line(UP + RIGHT, DOWN + RIGHT, color=YELLOW, stroke_width=5),
            Line(DOWN + RIGHT, DOWN + LEFT, color=GREEN, stroke_width=5),
            Line(DOWN + LEFT, UP + LEFT, color=PURPLE, stroke_width=5),
        ).scale(1.45).shift(RIGHT * 3.4)
        lb2 = cn("四条子路径", 18, PURPLE).next_to(edges, DOWN, buff=0.42)
        lb3 = Text("lag_ratio=1", font="Consolas", font_size=16,
                   color=GREY_B).next_to(lb2, DOWN, buff=0.1)

        tip = cn("Create：alpha 从 0 涨到 1，露出的部分跟着涨",
                 18, YELLOW).to_edge(DOWN, buff=0.45)
        self.play(FadeIn(tip), Create(sq), Create(edges, lag_ratio=1),
                  run_time=3.2)
        self.play(FadeIn(lb1), FadeIn(lb2), FadeIn(lb3), run_time=0.5)
        self.wait(0.5)

        tip2 = cn("Uncreate：rate_func 反向，画完从场景里移除",
                  18, YELLOW).to_edge(DOWN, buff=0.45)
        self.play(FadeOut(tip), run_time=0.25)
        self.play(FadeIn(tip2), run_time=0.3)
        self.play(Uncreate(sq), Uncreate(edges, lag_ratio=1), run_time=2.6)
        self.wait(0.4)
