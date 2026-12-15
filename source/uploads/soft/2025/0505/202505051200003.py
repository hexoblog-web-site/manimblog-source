# -*- coding: utf-8 -*-
"""ApplyWave：wave 沿 x 方向扫过，把每个点朝 direction 推一下。"""
from manim import *


class WaveDemo(Scene):
    def construct(self):
        title = Text("波浪形变：让文字起伏起来", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        sub = Text("ApplyWave · Homotopy", font="Consolas",
                   font_size=18, color=GREY_B).next_to(title, DOWN, buff=0.12)
        word = Text("WAVE", font="Consolas", font_size=72, color=BLUE)
        self.add(title, sub, word)

        note = Text("默认：向上推 0.2，一个波峰", font="STLiti",
                    font_size=19, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.3)
        self.play(ApplyWave(word, run_time=2.6))
        self.wait(0.3)

        note2 = Text("改方向向右，振幅 0.4，窗口 0.5", font="STLiti",
                     font_size=19, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeOut(note), run_time=0.2)
        self.play(FadeIn(note2), run_time=0.25)
        self.play(ApplyWave(word, direction=RIGHT, amplitude=0.4,
                            time_width=0.5, run_time=2.6))
        self.wait(0.3)

        note3 = Text("四个波纹，线性速率", font="STLiti",
                     font_size=19, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeOut(note2), run_time=0.2)
        self.play(FadeIn(note3), run_time=0.25)
        self.play(ApplyWave(word, ripples=4, rate_func=linear,
                            run_time=2.8))
        self.wait(0.4)
