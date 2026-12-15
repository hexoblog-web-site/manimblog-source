# -*- coding: utf-8 -*-
"""034 场景3：故事创作——标题逐字 + 正文手写 + reverse 反向删除与擦除。"""
from manim import *

CN = "STLiti"      # 中文说明专用中文字体
MONO = "Consolas"  # 纯英文/代码等宽字体


class StoryReverse(Scene):
    def construct(self):
        self.camera.background_color = "#0d0d1a"

        title = VGroup(
            Text("故事创作：reverse 反向顺序", font=CN, font_size=32, color=YELLOW, warn_missing_font=False),
            Text("reverse=False", font=MONO, font_size=18, color=WHITE, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.5).to_edge(UP, buff=0.3)
        self.play(FadeIn(title), run_time=0.5)

        # 标题：英文，Consolas，逐字出现增加神秘感
        cap1 = VGroup(
            Text("标题：", font=CN, font_size=17, color=TEAL, warn_missing_font=False),
            Text("AddTextLetterByLetter", font=MONO, font_size=16, color=WHITE, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.15).to_edge(LEFT, buff=0.8).shift(UP * 1.9)
        story_title = Text("The Mysterious Forest", font=MONO, font_size=42,
                           color=YELLOW, warn_missing_font=False)
        story_title.next_to(cap1, DOWN, buff=0.2).to_edge(LEFT, buff=0.8)
        self.play(FadeIn(cap1), run_time=0.4)
        self.play(AddTextLetterByLetter(story_title, time_per_char=0.05), run_time=1.2)

        # 正文：英文多行，Consolas，Write 手写式呈现
        cap2 = VGroup(
            Text("正文：", font=CN, font_size=17, color=BLUE, warn_missing_font=False),
            Text("Write", font=MONO, font_size=16, color=WHITE, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.15).next_to(story_title, DOWN, buff=0.55).to_edge(LEFT, buff=0.8)
        story = Text(
            "Once upon a time, there was\n"
            "a young adventurer who\n"
            "entered the forest.",
            font=MONO, font_size=26, color=WHITE, line_spacing=1.2,
            warn_missing_font=False,
        ).next_to(cap2, DOWN, buff=0.2).to_edge(LEFT, buff=0.8)
        self.play(FadeIn(cap2), run_time=0.4)
        self.play(Write(story, run_time=1.4))

        # Remove 从前往后删：reverse_rate_function=False（0.22.1 参数名）
        cap3 = VGroup(
            Text("删正文：", font=CN, font_size=17, color=ORANGE, warn_missing_font=False),
            Text("RemoveTextLetterByLetter(reverse_rate_function=False)",
                 font=MONO, font_size=14, color=WHITE, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.15).to_edge(RIGHT, buff=0.8).shift(UP * 1.4)
        self.play(FadeIn(cap3), run_time=0.4)
        self.play(RemoveTextLetterByLetter(story, time_per_char=0.03,
                                           reverse_rate_function=False), run_time=1.1)

        # Unwrite 从前往后擦标题
        cap4 = VGroup(
            Text("擦标题：", font=CN, font_size=17, color=GREY_B, warn_missing_font=False),
            Text("Unwrite(reverse=False)", font=MONO, font_size=16, color=WHITE, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.15).to_edge(RIGHT, buff=0.8).shift(DOWN * 0.6)
        self.play(FadeIn(cap4), run_time=0.4)
        self.play(Unwrite(story_title, reverse=False, run_time=0.9))

        note = VGroup(
            Text("reverse 家族让删除/擦除改从前往后，适合收束一段故事", font=CN,
                 font_size=17, color=GREEN, warn_missing_font=False),
        ).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(0.8)
