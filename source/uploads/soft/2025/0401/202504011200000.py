# -*- coding: utf-8 -*-
"""-a 把文件里所有 Scene 都渲一遍。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


def term(cmd, w=11.0, h=1.5, y=2.55):
    box = RoundedRectangle(corner_radius=0.16, width=w, height=h,
                           fill_color="#101319", fill_opacity=1,
                           stroke_color="#3B4459", stroke_width=2)
    prompt = Text("$", font="Consolas", font_size=26, color=YELLOW)
    body = Text(cmd, font="Consolas", font_size=24, color="#9BE7B0")
    row = VGroup(prompt, body).arrange(RIGHT, buff=0.18)
    row.move_to(box.get_center())
    return VGroup(box, row).move_to(UP * y), body


def card(name, color):
    box = RoundedRectangle(corner_radius=0.12, width=3.0, height=1.2,
                           stroke_color=color, stroke_width=2.4,
                           fill_color=color, fill_opacity=0.08)
    return VGroup(box, mono(name, 23, color))


class AllScenes(Scene):
    def construct(self):
        title = cn("-a 一次渲完文件里所有场景", 26).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)
        t, body = term("manim -ql scenes.py -a")
        self.play(FadeIn(t), run_time=0.5)
        self.play(AddTextLetterByLetter(body, time_per_char=0.045), run_time=1.5)
        self.wait(0.4)

        names = [("Alpha", TEAL), ("Mike", ORANGE), ("Zeta", PINK)]
        cards = VGroup(*[card(n, c) for n, c in names]).arrange(RIGHT, buff=0.55)
        cards.next_to(t, DOWN, buff=0.75)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in cards],
                              lag_ratio=0.35), run_time=1.8)

        outs = VGroup(*[mono(n + ".mp4", 16, "#9BE7B0").next_to(cards[i], DOWN,
                                                                buff=0.22)
                        for i, (n, _) in enumerate(names)])
        self.play(LaggedStart(*[FadeIn(o, shift=DOWN * 0.12) for o in outs],
                              lag_ratio=0.3), run_time=1.2)
        self.wait(0.4)

        c = cap("-a / --write_all", "三个类各出一个同名 mp4，落在同一个画质目录")
        self.play(FadeIn(c), run_time=0.4)
        self.wait(2.0)
