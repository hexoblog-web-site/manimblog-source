# -*- coding: utf-8 -*-
"""034 场景0：字符结构与 AddTextLetterByLetter——每个字符就是一个 submobject 字形。"""
from manim import *

CN = "STLiti"      # 中文说明专用中文字体
MONO = "Consolas"  # 纯英文/代码等宽字体


class CharStructure(Scene):
    def construct(self):
        self.camera.background_color = "#0d0d1a"

        # 标题：中文 + 英文 API 名混排
        title = VGroup(
            Text("文字逐字出现", font=CN, font_size=40, color=YELLOW, warn_missing_font=False),
            Text("AddTextLetterByLetter", font=MONO, font_size=22, color=WHITE, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.5).to_edge(UP, buff=0.3)
        sub = VGroup(
            Text("每个可见字符 = 一个 ", font=CN, font_size=18, color=GREY_B, warn_missing_font=False),
            Text("submobject", font=MONO, font_size=18, color=TEAL, warn_missing_font=False),
            Text(" 字形", font=CN, font_size=18, color=GREY_B, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.05).next_to(title, DOWN, buff=0.12)
        self.play(FadeIn(title), FadeIn(sub), run_time=0.6)

        # 左：6 个字形方块，错峰淡入演示"逐字"结构
        cap_l = VGroup(
            Text("① 字符结构：", font=CN, font_size=18, color=BLUE, warn_missing_font=False),
            Text("'", font=MONO, font_size=18, color=WHITE, warn_missing_font=False),
            Text("文字逐字出现", font=CN, font_size=18, color=WHITE, warn_missing_font=False),
            Text("'", font=MONO, font_size=18, color=WHITE, warn_missing_font=False),
            Text(" = 6 字形", font=CN, font_size=18, color=BLUE, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.1)
        cap_l.to_edge(LEFT, buff=0.8).shift(UP * 1.35)
        cells = VGroup()
        for ch in "文字逐字出现":
            cells.add(VGroup(
                Square(side_length=0.62, color=BLUE, stroke_width=1.6),
                Text(ch, font=CN, font_size=30, color=WHITE, warn_missing_font=False),
            ))
        cells.arrange(RIGHT, buff=0.16).next_to(cap_l, DOWN, buff=0.25)
        cells.to_edge(LEFT, buff=0.8)
        self.play(FadeIn(cap_l), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.35) for c in cells],
                              lag_ratio=0.22), run_time=1.5)

        # 右：AddTextLetterByLetter 真正逐字入场
        cap_r = VGroup(
            Text("② 内置动画：", font=CN, font_size=18, color=TEAL, warn_missing_font=False),
            Text("AddTextLetterByLetter", font=MONO, font_size=17, color=WHITE, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.12)
        cap_r.to_edge(RIGHT, buff=0.8).shift(UP * 1.35)
        demo = Text("文字逐字出现", font=CN, font_size=42, color=YELLOW, warn_missing_font=False)
        demo.next_to(cap_r, DOWN, buff=0.35).to_edge(RIGHT, buff=0.8)
        self.play(FadeIn(cap_r), run_time=0.4)
        self.play(AddTextLetterByLetter(demo, time_per_char=0.09), run_time=1.4)

        # 底部对比：字体选错会拆成 30 字形（方块回退）
        cmp1 = VGroup(
            Text("font = ", font=MONO, font_size=17, color=GREY_B, warn_missing_font=False),
            Text('"STLiti"', font=MONO, font_size=17, color=GREEN, warn_missing_font=False),
            Text("  ->  6 字形，清晰", font=CN, font_size=17, color=GREEN, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.08)
        cmp2 = VGroup(
            Text("font = ", font=MONO, font_size=17, color=GREY_B, warn_missing_font=False),
            Text('"Consolas"', font=MONO, font_size=17, color=RED, warn_missing_font=False),
            Text("  ->  30 字形，方块回退", font=CN, font_size=17, color=RED, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.08)
        cmps = VGroup(cmp1, cmp2).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        cmps.to_edge(LEFT, buff=0.8).shift(DOWN * 1.7)
        self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.2) for c in cmps],
                              lag_ratio=0.3), run_time=0.9)

        note = VGroup(
            Text("结论：", font=CN, font_size=17, color=GREEN, warn_missing_font=False),
            Text("逐字动画的本质，就是让每个字形依次入场", font=CN,
                 font_size=17, color=WHITE, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.12).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.0)
