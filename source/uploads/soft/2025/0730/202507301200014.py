# -*- coding: utf-8 -*-
# 三段式：FadeIn → Rotate → FadeOut，底部时间轴逐段点亮
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> ChainDemo

from manim import *


class ChainDemo(Scene):
    def construct(self):
        title = Text("三段串联：入场 → 旋转 → 退场", font_size=34)
        title.to_edge(UP, buff=0.35)
        title.add_background_rectangle(opacity=0.85, buff=0.12)
        self.play(Write(title))
        self.bring_to_front(title)

        sq = Square(side_length=1.7, color=BLUE, stroke_width=6)
        sq.shift(UP * 0.55)

        names = ["① FadeIn", "② Rotate(PI/4)", "③ FadeOut"]
        stages = VGroup(*[Text(t, font_size=24) for t in names])
        stages.arrange(RIGHT, buff=0.9)
        stages.to_edge(DOWN, buff=1.6)
        stages.set_opacity(0.28)
        self.add(stages)

        self.play(FadeIn(sq), stages[0].animate.set_opacity(1), run_time=1.3)
        self.wait(0.4)
        self.play(Rotate(sq, PI / 4), stages[1].animate.set_opacity(1), run_time=1.5)
        self.wait(0.4)
        self.play(FadeOut(sq), stages[2].animate.set_opacity(1), run_time=1.2)
        self.wait(0.5)

        note = Text("每段 self.play() 默认 1 秒，用 run_time 改", font_size=23)
        note.to_edge(DOWN, buff=0.5)
        self.play(Write(note), run_time=1.0)
        self.wait(1.5)
