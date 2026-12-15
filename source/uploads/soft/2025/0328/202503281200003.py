# -*- coding: utf-8 -*-
"""use_vectorized：一次拿到整段 t 数组，函数必须回传同长度点列。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class Vectorized(Scene):
    def construct(self):
        title = cn("一次一个点，还是一次一整段", 26).to_edge(UP, buff=0.26)
        tr = (0, TAU, 0.1)

        def rose(t):
            r = np.sin(2 * t)
            return np.array([r * np.cos(t), r * np.sin(t), 0.0])

        scalar_curve = ParametricFunction(rose, t_range=tr, color=ORANGE,
                                          stroke_width=3).scale(2.0).shift(LEFT * 3.2)

        def rose_vec(t):
            r = np.sin(2 * t)
            z = np.zeros_like(t)
            return np.array([r * np.cos(t), r * np.sin(t), z])

        vec_curve = ParametricFunction(rose_vec, t_range=tr,
                                       use_vectorized=True, color=TEAL,
                                       stroke_width=3)
        vec_curve.scale(2.0).shift(RIGHT * 3.2)

        ls = VGroup(mono("t -> float", 18, ORANGE),
                    cn("逐点调用，函数被调用数百次", 16, ORANGE)).arrange(
                        DOWN, buff=0.06).move_to(LEFT * 3.2 + DOWN * 2.05)
        lv = VGroup(mono("t -> ndarray", 18, TEAL),
                    cn("整段传入，函数只调用一次", 16, TEAL)).arrange(
                        DOWN, buff=0.06).move_to(RIGHT * 3.2 + DOWN * 2.05)

        self.play(FadeIn(title), run_time=0.6)
        self.play(Create(scalar_curve), FadeIn(ls), run_time=1.7)
        self.play(Create(vec_curve), FadeIn(lv), run_time=1.7)
        c0 = cap("z must be ndarray, not scalar 0",
                 "向量版第三维要同长度，用 zeros_like", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("same t_range, same 252 points",
                 "两条线重合，区别只在调用方式", TEAL)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c1), FadeOut(title), run_time=0.5)
