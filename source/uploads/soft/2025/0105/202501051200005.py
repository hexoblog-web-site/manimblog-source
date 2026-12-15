# -*- coding: utf-8 -*-
"""-t 才出真透明；-o 改名，-0 只对序列帧补零有效。"""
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


class AlphaAndName(Scene):
    def construct(self):
        title = cn("透明与命名：-t / -o / -0", 26).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        # 左：-s 出的 PNG 有 alpha 通道但全不透明
        l1 = mono("-s", 19, YELLOW).shift(LEFT * 4.6 + UP * 1.9)
        s1 = Rectangle(width=1.9, height=1.15, fill_color="#000000",
                       fill_opacity=1, stroke_color=GREY_D, stroke_width=1.6)
        s1.shift(LEFT * 4.6 + UP * 0.9)
        c1 = Circle(radius=0.34, color=BLUE_C, stroke_width=3,
                    fill_opacity=0.4).move_to(s1.get_center())
        n1 = mono("alpha 255", 14, GREY_B).next_to(s1, DOWN, buff=0.14)

        # 右：-s -t 真透明，用棋盘格示意
        l2 = mono("-s -t", 19, TEAL_C).shift(LEFT * 1.4 + UP * 1.9)
        s2 = Rectangle(width=1.9, height=1.15, fill_color="#F6F9FE",
                       fill_opacity=1, stroke_color=TEAL_C, stroke_width=1.6)
        s2.shift(LEFT * 1.4 + UP * 0.9)
        checker = VGroup()
        for r in range(3):
            for c in range(4):
                if (r + c) % 2 == 0:
                    sq = Rectangle(width=1.9 / 4, height=1.15 / 3,
                                   fill_color="#D6DEEA", fill_opacity=1,
                                   stroke_width=0)
                    sq.move_to(s2.get_corner(UL)
                               + RIGHT * (c + 0.5) * 1.9 / 4
                               + DOWN * (r + 0.5) * 1.15 / 3)
                    checker.add(sq)
        c2 = Circle(radius=0.34, color=TEAL_C, stroke_width=3,
                    fill_opacity=0.4).move_to(s2.get_center())
        n2 = mono("alpha 0..255", 14, TEAL_C).next_to(s2, DOWN, buff=0.14)

        self.play(FadeIn(l1), FadeIn(s1), FadeIn(c1), run_time=0.6)
        self.play(FadeIn(n1), run_time=0.4)
        self.play(FadeIn(l2), FadeIn(s2), FadeIn(checker), FadeIn(c2),
                  run_time=0.7)
        self.play(FadeIn(n2), run_time=0.4)

        # 右侧命名规则
        rules = VGroup(
            mono("-o myframe", 16, YELLOW),
            mono("-> images/demo/myframe.png", 14, GREY_B),
            mono("-0 4", 16, YELLOW),
            mono("-> png-sequence only: 0000.png", 14, GREY_B),
        ).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        rules.shift(RIGHT * 3.9 + DOWN * 0.5)
        box = SurroundingRectangle(rules, buff=0.26, color=BLUE_C,
                                   stroke_width=2)
        self.play(Create(box), run_time=0.5)
        self.play(FadeIn(rules), run_time=0.7)

        c0 = cap("-t: alpha channel / -o: custom name",
                 "不加 -t 的 PNG 仍是黑底，-0 对单张末帧不起作用", TEAL_C)
        self.play(FadeIn(c0), run_time=0.6)
        self.wait(2.0)
