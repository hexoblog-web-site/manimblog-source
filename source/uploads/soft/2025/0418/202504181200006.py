# -*- coding: utf-8 -*-
"""同一个 Create，换三种 rate_func，同一时刻露出的比例就不同。"""
from manim import *
import numpy as np


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


class RateFuncCompare(Scene):
    def construct(self):
        title = cn("rate_func 决定同一时刻画到哪", 28).to_edge(UP, buff=0.4)
        sub = Text("rate_func=lambda x: ...", font="Consolas",
                   font_size=17, color=GREY_B).next_to(title, DOWN, buff=0.14)
        self.add(title, sub)

        specs = [
            (lambda x: x, "linear", "匀速", TEAL),
            (lambda x: np.sqrt(x), "sqrt(x)", "起手最快", GREEN),
            (lambda x: x ** 2, "x**2", "起手最慢", ORANGE),
        ]
        xs = [-4.1, 0.0, 4.1]
        cards = VGroup()
        for (fn, code, note, col), x in zip(specs, xs):
            sq = Square(side_length=2.5, color=col, stroke_width=3)
            sq.move_to(RIGHT * x + UP * 0.25)
            tag = Text(code, font="Consolas", font_size=17, color=col)
            tag.next_to(sq, DOWN, buff=0.4)
            cap = cn(note, 16, GREY_B).next_to(tag, DOWN, buff=0.12)
            cards.add(VGroup(sq, tag, cap))

        tip = cn("三个框同时开画，露出的长度不一样", 18, YELLOW)
        tip.to_edge(DOWN, buff=0.4)
        self.play(FadeIn(tip), run_time=0.4)
        self.play(*[Create(c[0], rate_func=f) for c, (f, _, _, _) in zip(cards, specs)],
                  run_time=3.0)
        self.play(*[FadeIn(c[1]) for c in cards], *[FadeIn(c[2]) for c in cards],
                  run_time=0.6)
        self.wait(0.6)

        tip2 = cn("Uncreate 把速率函数倒过来：起手快的，收尾就慢", 18, YELLOW)
        tip2.to_edge(DOWN, buff=0.4)
        self.play(FadeOut(tip), run_time=0.25)
        self.play(FadeIn(tip2), run_time=0.3)
        self.play(*[Uncreate(c[0], rate_func=f)
                    for c, (f, _, _, _) in zip(cards, specs)], run_time=2.8)
        self.wait(0.4)
