# -*- coding: utf-8 -*-
"""-o 只能配单场景，和 -a 一起用直接报错。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


def term(cmd, w=11.2, h=1.3, y=2.75):
    box = RoundedRectangle(corner_radius=0.16, width=w, height=h,
                           fill_color="#101319", fill_opacity=1,
                           stroke_color="#3B4459", stroke_width=2)
    prompt = Text("$", font="Consolas", font_size=24, color=YELLOW)
    body = Text(cmd, font="Consolas", font_size=22, color="#9BE7B0")
    row = VGroup(prompt, body).arrange(RIGHT, buff=0.16)
    row.move_to(box.get_center())
    return VGroup(box, row).move_to(UP * y), body


class OutputFileTrap(Scene):
    def construct(self):
        title = cn("-o 只能配单个场景", 26).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)
        t, body = term("manim -ql scenes.py -a -o all.mp4")
        self.play(FadeIn(t), run_time=0.5)
        self.play(AddTextLetterByLetter(body, time_per_char=0.04), run_time=1.6)
        self.wait(0.5)

        err = VGroup(
            mono("ValueError: --output_file can only be used", 20, RED),
            mono("when rendering exactly one scene.", 20, RED),
            mono("Remove --write_all or select a single scene.", 20, "#E8A0A0"),
        ).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
        err.next_to(t, DOWN, buff=0.5).shift(LEFT * 0.4)
        box = SurroundingRectangle(err, color=RED, buff=0.26, corner_radius=0.12)
        box.set_fill(RED, opacity=0.08)
        self.play(FadeIn(box), LaggedStart(*[FadeIn(e) for e in err],
                                           lag_ratio=0.25), run_time=1.6)

        c1 = cap("-a -o all.mp4", "多个场景共用一个输出名，名字没法分，直接拒绝")
        self.play(FadeIn(c1), run_time=0.4)
        self.wait(1.6)

        self.play(FadeOut(box), FadeOut(err), FadeOut(c1), run_time=0.4)
        t2, body2 = term("manim -ql scenes.py Mike -o demo.mp4", y=2.75)
        self.play(FadeOut(t), FadeIn(t2), run_time=0.5)
        self.play(AddTextLetterByLetter(body2, time_per_char=0.04), run_time=1.6)

        ok = mono("demo.mp4", 16, "#9BE7B0").next_to(t2, DOWN, buff=0.35)
        c2 = cap("scenes.py Mike -o demo.mp4", "只留一个场景，名字才有唯一归属")
        self.play(FadeIn(ok, shift=DOWN * 0.1), FadeIn(c2), run_time=0.7)
        self.wait(1.8)
