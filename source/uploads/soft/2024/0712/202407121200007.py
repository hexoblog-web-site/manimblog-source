# -*- coding: utf-8 -*-
"""073 支1: tempconfig 是 contextmanager 函数，with 内改、退出自动还原。"""
from manim import *


class TempConfigScope(Scene):
    def construct(self):
        kw = dict(font="STLiti")
        title = Text("tempconfig：临时改配置，退出自动还原", font_size=34, color=RED, **kw).to_edge(UP, buff=0.35)
        rule = Line(LEFT * 6.6, RIGHT * 6.6, color=BLUE_B, stroke_width=3).next_to(title, DOWN, buff=0.18)
        self.play(FadeIn(title), FadeIn(rule), run_time=0.7)

        # 三幕：with 前 / with 内 / with 后，用 frame_rate 做例子
        states = [
            ("with 之前", "frame_rate = 60", GREY_B),
            ("with tempconfig(...) 内", "frame_rate = 99", GREEN),
            ("with 结束之后", "frame_rate = 60（还原）", BLUE),
        ]
        cards = VGroup()
        for head, val, color in states:
            h = Text(head, font_size=24, color=color, **kw)
            v = Text(val, font_size=26, color=WHITE, font="Consolas")
            card = VGroup(h, v).arrange(DOWN, buff=0.28)
            card.add(SurroundingRectangle(card, color=color, buff=0.25, stroke_width=2))
            cards.add(card)
        cards.arrange(RIGHT, buff=0.7).shift(DOWN * 0.3)
        for c in cards:
            self.play(FadeIn(c), run_time=0.6)
        self.wait(0.5)

        arrow1 = Arrow(cards[0].get_right() + RIGHT * 0.05, cards[1].get_left() + LEFT * 0.05,
                       color=YELLOW, stroke_width=3, buff=0)
        arrow2 = Arrow(cards[1].get_right() + RIGHT * 0.05, cards[2].get_left() + LEFT * 0.05,
                       color=YELLOW, stroke_width=3, buff=0)
        self.play(GrowArrow(arrow1), GrowArrow(arrow2), run_time=0.5)
        self.wait(0.5)

        code = Text("with tempconfig({'frame_rate': 99}): ...",
                    font_size=22, color=YELLOW, font="Consolas").to_edge(DOWN, buff=0.4)
        self.play(FadeIn(code), run_time=0.5)
        self.wait(2.0)
