# -*- coding: utf-8 -*-
"""071 支1: tempconfig 源码四步拆解 —— copy / filter / update / try-finally。"""
from manim import *


class TempConfigSource(Scene):
    def construct(self):
        kw = dict(font="STLiti")
        title = Text("tempconfig 源码：四步完成临时覆盖", font_size=36, color=RED, **kw).to_edge(UP, buff=0.35)
        rule = Line(LEFT * 6.6, RIGHT * 6.6, color=BLUE_B, stroke_width=3).next_to(title, DOWN, buff=0.18)
        self.play(FadeIn(title), FadeIn(rule), run_time=0.7)

        steps = [
            ("1. original = config.copy()", "先备份整个 config", BLUE),
            ("2. temp = {k:v for k,v in temp.items() if k in original}", "未知键被过滤掉", GREEN),
            ("3. config.update(temp)", "原地改，不改引用", TEAL),
            ("4. try: yield / finally: config.update(original)", "退出必还原", ORANGE),
        ]
        rows = VGroup()
        for code, desc, color in steps:
            code_t = Text(code, font_size=19, color=color, font="Consolas")
            desc_t = Text(desc, font_size=19, color=GREY_B, **kw)
            row = VGroup(code_t, desc_t).arrange(RIGHT, buff=0.5)
            rows.add(row)
        rows.arrange(DOWN, buff=0.42, aligned_edge=LEFT).shift(DOWN * 0.3)
        for r in rows:
            self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.6)
        self.wait(0.5)

        note = Text("关键：用 update 原地改同一个对象，所有模块一起看到变化",
                    font_size=21, color=YELLOW, **kw).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(2.2)
