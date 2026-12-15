# -*- coding: utf-8 -*-
"""-s 等价于 --format png：两条命令产出同一张图。"""
import os
os.environ["PATH"] = os.pathsep.join([
    "D:/manim-tools/TinyTeX/TinyTeX/bin/windows", os.environ.get("PATH", "")])
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


def term_box(cmd, color):
    box = RoundedRectangle(width=10.0, height=0.8, corner_radius=0.1,
                           fill_color="#111827", fill_opacity=1,
                           stroke_color=color, stroke_width=1.8)
    txt = mono(cmd, 19, color)
    txt.move_to(box.get_center())
    return VGroup(box, txt)


class StillVsFormat(Scene):
    def construct(self):
        title = cn("-s 等价于 --format png", 26).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        r1 = term_box("manim -ql -s demo.py DemoScene", GREEN_C).shift(UP * 1.9)
        r2 = term_box("manim -ql --format png demo.py DemoScene",
                      TEAL_C).shift(UP * 0.85)
        self.play(FadeIn(r1), run_time=0.5)
        self.play(FadeIn(r2), run_time=0.5)

        eq = mono("==", 30, YELLOW).shift(DOWN * 0.02)
        self.play(FadeIn(eq, scale=0.5), run_time=0.4)

        card = RoundedRectangle(width=9.2, height=0.92, corner_radius=0.1,
                                fill_color="#F6F9FE", fill_opacity=1,
                                stroke_color=YELLOW, stroke_width=2)
        card.shift(DOWN * 1.3)
        out = mono("DemoScene_ManimCE_v0.22.1.png", 19, BLUE_C)
        out.move_to(card.get_center())
        self.play(FadeIn(card), run_time=0.4)
        self.play(FadeIn(out), run_time=0.5)

        c0 = cap("--format [auto|none|png|png-sequence|gif|mp4|webm|mov]",
                 "-s 只是 --format png 的简写，产物完全一致", TEAL_C)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.6)
