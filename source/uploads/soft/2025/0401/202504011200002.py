# -*- coding: utf-8 -*-
"""不点名只渲一个；多个场景会进交互选择。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


def term(cmd, w=11.0, h=1.4, y=2.6):
    box = RoundedRectangle(corner_radius=0.16, width=w, height=h,
                           fill_color="#101319", fill_opacity=1,
                           stroke_color="#3B4459", stroke_width=2)
    prompt = Text("$", font="Consolas", font_size=25, color=YELLOW)
    body = Text(cmd, font="Consolas", font_size=23, color="#9BE7B0")
    row = VGroup(prompt, body).arrange(RIGHT, buff=0.18)
    row.move_to(box.get_center())
    return VGroup(box, row).move_to(UP * y), body


def card(name, color, op=1.0):
    box = RoundedRectangle(corner_radius=0.12, width=2.7, height=1.1,
                           stroke_color=color, stroke_width=2.4,
                           fill_color=color, fill_opacity=0.08 * op)
    txt = mono(name, 21, color)
    return VGroup(box, txt)


class PickScene(Scene):
    def construct(self):
        title = cn("点名只渲一个，不点名要选", 26).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)
        t, body = term("manim -ql scenes.py Mike")
        self.play(FadeIn(t), run_time=0.5)
        self.play(AddTextLetterByLetter(body, time_per_char=0.05), run_time=1.4)

        cards = VGroup(card("Alpha", TEAL), card("Mike", ORANGE),
                       card("Zeta", PINK)).arrange(RIGHT, buff=0.5)
        cards.next_to(t, DOWN, buff=0.6)
        self.play(FadeIn(cards), run_time=1.2)
        self.play(cards[0].animate.set_opacity(0.3),
                  cards[2].animate.set_opacity(0.3), run_time=0.8)
        out = mono("Mike.mp4", 16, "#9BE7B0").next_to(cards[1], DOWN, buff=0.2)
        self.play(FadeIn(out), run_time=0.5)

        c1 = cap("manim -ql scenes.py Mike", "只有点名的类被执行，另外两个不动")
        self.play(FadeIn(c1), run_time=0.4)
        self.wait(1.4)

        self.play(FadeOut(c1), FadeOut(out), run_time=0.3)
        t2, body2 = term("manim -ql scenes.py", y=2.6)
        self.play(FadeOut(t), FadeOut(cards), FadeIn(t2), run_time=0.5)
        self.play(AddTextLetterByLetter(body2, time_per_char=0.05), run_time=1.2)

        menu = VGroup(mono("1: Alpha", 26, TEAL), mono("2: Mike", 26, ORANGE),
                      mono("3: Zeta", 26, PINK),
                      mono("[1-3, *]: 1,3", 26, GREY_B)).arrange(
            DOWN, buff=0.3, aligned_edge=LEFT)
        menu.next_to(t2, DOWN, buff=0.55)
        box = SurroundingRectangle(menu, color="#3B4459", buff=0.34,
                                   corner_radius=0.12)
        self.play(FadeIn(box), LaggedStart(*[FadeIn(m) for m in menu],
                                           lag_ratio=0.25), run_time=1.4)

        c2 = cap("prompt_user_for_choice", "不给名字且不止一个场景，先让你选编号")
        self.play(FadeIn(c2), run_time=0.4)
        self.wait(1.6)
