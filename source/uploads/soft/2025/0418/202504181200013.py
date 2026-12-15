# -*- coding: utf-8 -*-
"""ShowIncreasingSubsets 保留已出现的；ShowSubmobjectsOneByOne 只留当前一个。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def grid():
    g = VGroup()
    for x in range(3):
        for y in range(3):
            sq = Square(side_length=0.8, stroke_width=2.5,
                        stroke_color=TEAL, fill_opacity=0.9,
                        fill_color=BLUE_E)
            sq.move_to(RIGHT * (x - 1) * 0.92 + UP * (y - 1) * 0.92)
            g.add(sq)
    return g


class SubsetsCompare(Scene):
    def construct(self):
        title = cn("同样是逐个显示，一个留下一个不留", 28).to_edge(UP, buff=0.4)
        sub = Text("int_func: floor  vs  ceil", font="Consolas",
                   font_size=17, color=GREY_B).next_to(title, DOWN, buff=0.14)
        self.add(title, sub)

        g1 = grid().move_to(LEFT * 3.4)
        g2 = g1.copy().shift(RIGHT * 6.8)

        name1 = Text("ShowIncreasingSubsets", font="Consolas",
                     font_size=15, color=TEAL).next_to(g1, UP, buff=0.4)
        name2 = Text("ShowSubmobjectsOneByOne", font="Consolas",
                     font_size=15, color=ORANGE).next_to(g2, UP, buff=0.4)
        tag1 = cn("走过的都留着", 16, TEAL).next_to(g1, DOWN, buff=0.35)
        tag2 = cn("只留当前一个", 16, ORANGE).next_to(g2, DOWN, buff=0.35)
        self.add(name1, name2, tag1, tag2)

        tip = cn("左：已经出现的保持不透明；右：上一个被抹掉", 17, YELLOW)
        tip.to_edge(DOWN, buff=0.4)
        self.play(FadeIn(tip), run_time=0.4)
        self.play(ShowIncreasingSubsets(g1),
                  ShowSubmobjectsOneByOne(g2), run_time=3.2)
        self.wait(0.6)
        tip2 = cn("两者都在改 opacity，区别只在 update_submobject_list",
                  17, YELLOW).to_edge(DOWN, buff=0.4)
        self.play(FadeOut(tip), run_time=0.25)
        self.play(FadeIn(tip2), run_time=0.3)
        self.wait(0.8)
