# -*- coding: utf-8 -*-
"""-s 的真实机制：时间序列被压成单点 [run_time]，只算末态。"""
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


class SkipMechanism(Scene):
    def construct(self):
        title = cn("-s 把时间轴压成一个点", 26).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        # 上：普通模式，一排帧点
        la = mono("skip_animations = False", 17, BLUE_C).shift(UP * 2.1)
        axis1 = Line(LEFT * 5.6, RIGHT * 5.6, color=GREY_B, stroke_width=2)
        axis1.shift(UP * 1.25)
        dots = VGroup(*[Dot(radius=0.072, color=BLUE_C) for _ in range(17)])
        dots.arrange(RIGHT, buff=0.42).move_to(axis1.get_center())
        t1 = mono("33 frames", 16, BLUE_C).next_to(axis1, RIGHT, buff=0.3)
        self.play(FadeIn(la), run_time=0.5)
        self.play(Create(axis1), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in dots],
                              lag_ratio=0.06), run_time=1.0)
        self.play(FadeIn(t1), run_time=0.4)

        # 下：-s，只留最后一个点
        lb = mono("skip_animations = True", 17, YELLOW).shift(DOWN * 0.15)
        axis2 = Line(LEFT * 5.6, RIGHT * 5.6, color=GREY_B, stroke_width=2)
        axis2.shift(DOWN * 1.0)
        marks = [Circle(radius=0.072, color=GREY_D, stroke_width=1.4)
                 for _ in range(16)] + [Dot(radius=0.11, color=YELLOW)]
        hollow = VGroup(*marks).arrange(RIGHT, buff=0.42)
        hollow.move_to(axis2.get_center())
        last = marks[-1]
        t2 = mono("1 frame", 16, YELLOW).next_to(axis2, RIGHT, buff=0.3)
        self.play(FadeIn(lb), run_time=0.5)
        self.play(Create(axis2), run_time=0.5)
        self.play(FadeIn(hollow), run_time=0.7)
        self.play(last.animate.scale(1.5), run_time=0.5)

        c0 = cap("times = [run_time] if skip else arange(0, run_time, 1/fps)",
                 "只剩末态一个时间点，中间帧一帧都不插值", YELLOW)
        self.play(FadeIn(c0), run_time=0.6)
        self.play(FadeIn(t2), run_time=0.3)
        self.wait(1.8)
