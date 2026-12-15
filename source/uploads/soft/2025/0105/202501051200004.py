# -*- coding: utf-8 -*-
"""-s 只出一张，--format png-sequence 每帧一张，且放在同名子目录。"""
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


class PngSequence(Scene):
    def construct(self):
        title = cn("-s 一张 vs png-sequence 每帧一张", 26).to_edge(
            UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        # 左：-s 一张
        lt = mono("-s", 22, YELLOW).shift(LEFT * 3.6 + UP * 2.0)
        big = RoundedRectangle(width=2.5, height=1.55, corner_radius=0.08,
                               fill_color=BLUE_E, fill_opacity=0.5,
                               stroke_color=YELLOW, stroke_width=2.6)
        big.shift(LEFT * 3.6 + UP * 0.72)
        bt = mono("1 file", 17, YELLOW).next_to(big, DOWN, buff=0.16)
        bp = mono(".../DemoScene_ManimCE_v0.22.1.png", 13, GREY_B)
        bp.next_to(bt, DOWN, buff=0.16)
        self.play(FadeIn(lt), run_time=0.4)
        self.play(FadeIn(big, scale=0.9), run_time=0.6)
        self.play(FadeIn(bt), FadeIn(bp), run_time=0.5)

        # 右：png-sequence 很多张
        rt = mono("--format png-sequence", 20, TEAL_C).shift(
            RIGHT * 3.1 + UP * 2.0)
        seq = VGroup()
        for r in range(2):
            for c in range(5):
                q = Rectangle(width=0.62, height=0.42, fill_color=TEAL_E,
                              fill_opacity=0.5, stroke_color=TEAL_C,
                              stroke_width=1.6)
                q.move_to(RIGHT * 3.1 + UP * 1.15 + RIGHT * (c - 2) * 0.72
                          + DOWN * r * 0.54)
                seq.add(q)
        st = mono("28 files", 17, TEAL_C).shift(RIGHT * 3.1 + DOWN * 0.25)
        sp = mono(".../DemoScene/0000.png, 0001.png, ...", 13, GREY_B)
        sp.next_to(st, DOWN, buff=0.16)
        self.play(FadeIn(rt), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(q, scale=0.8) for q in seq],
                              lag_ratio=0.08), run_time=1.2)
        self.play(FadeIn(st), FadeIn(sp), run_time=0.5)

        c0 = cap("png-sequence: every frame -> images/<file>/<scene>/0000.png",
                 "序列帧多套一层同名子目录，-s 直接放在脚本名目录下", TEAL_C)
        self.play(FadeIn(c0), run_time=0.6)
        self.wait(1.8)
