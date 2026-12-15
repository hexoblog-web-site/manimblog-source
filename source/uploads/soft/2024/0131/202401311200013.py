# -*- coding: utf-8 -*-
"""035 场景3：t2c 局部着色 / t2g 局部渐变 / MarkupText 富文本。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class TextColorScene(Scene):
    def construct(self):
        self.camera.background_color = "#0d0d1a"
        title = VGroup(
            Text("局部着色与渐变", font=CN, font_size=36, color=YELLOW),
            Text("t2c / t2g / MarkupText", font=MONO, font_size=18, color=WHITE),
        ).arrange(RIGHT, buff=0.5).to_edge(UP, buff=0.4)
        self.play(FadeIn(title), run_time=0.6)

        # t2c 局部着色
        tag1 = VGroup(
            Text("t2c 局部着色：", font=CN, font_size=18, color=TEAL),
            Text('{"', font=MONO, font_size=15, color=GREY_B),
            Text("红", font=CN, font_size=15, color=GREY_B),
            Text('":RED, "', font=MONO, font_size=15, color=GREY_B),
            Text("绿", font=CN, font_size=15, color=GREY_B),
            Text('":GREEN, "', font=MONO, font_size=15, color=GREY_B),
            Text("蓝", font=CN, font_size=15, color=GREY_B),
            Text('":BLUE}', font=MONO, font_size=15, color=GREY_B),
        ).arrange(RIGHT, buff=0.02)
        tag1.to_edge(LEFT, buff=0.8).shift(UP * 1.4)
        t2c = Text("红绿蓝", font=CN, font_size=44, warn_missing_font=False,
                   t2c={"红": RED, "绿": GREEN, "蓝": BLUE})
        t2c.next_to(tag1, DOWN, buff=0.2).align_to(tag1, LEFT)
        self.play(FadeIn(tag1), run_time=0.4)
        self.play(Write(t2c), run_time=0.7)

        # t2g 局部渐变
        tag2 = VGroup(
            Text("t2g 局部渐变：", font=CN, font_size=18, color=ORANGE),
            Text('{"', font=MONO, font_size=15, color=GREY_B),
            Text("文字", font=CN, font_size=15, color=GREY_B),
            Text('": [RED, ORANGE, YELLOW]}', font=MONO,
                 font_size=15, color=GREY_B),
        ).arrange(RIGHT, buff=0.02)
        tag2.to_edge(LEFT, buff=0.8).shift(UP * 0.1)
        t2g = Text("渐变文字", font=CN, font_size=44, warn_missing_font=False,
                   t2g={"文字": [RED, ORANGE, YELLOW]})
        t2g.next_to(tag2, DOWN, buff=0.2).align_to(tag2, LEFT)
        self.play(FadeIn(tag2), run_time=0.4)
        self.play(Write(t2g), run_time=0.7)

        # MarkupText 富文本
        tag3 = VGroup(
            Text("MarkupText 富文本：", font=CN, font_size=18, color=BLUE),
            Text("<b>/<i>/<span fgcolor>", font=MONO, font_size=15, color=GREY_B),
        ).arrange(RIGHT, buff=0.2)
        tag3.to_edge(LEFT, buff=0.8).shift(DOWN * 1.2)
        mt = MarkupText(
            '<b>粗体</b> <i>斜体</i> <span fgcolor="yellow">黄色中文</span>',
            font=CN, font_size=30, warn_missing_font=False)
        mt.next_to(tag3, DOWN, buff=0.2).align_to(tag3, LEFT)
        self.play(FadeIn(tag3), run_time=0.4)
        self.play(FadeIn(mt), run_time=0.6)
        self.wait(1.2)
