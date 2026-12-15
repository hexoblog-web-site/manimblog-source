# -*- coding: utf-8 -*-
"""034 场景1：知识讲解——逐字提问 + 手写答案 + 逐字删除 + 擦除，串起四种动画。"""
from manim import *

CN = "STLiti"      # 中文说明专用中文字体
MONO = "Consolas"  # 纯英文/代码等宽字体


class KnowledgeFlow(Scene):
    def construct(self):
        self.camera.background_color = "#0d0d1a"

        title = VGroup(
            Text("知识讲解：四种动画串成一段", font=CN, font_size=34, color=YELLOW, warn_missing_font=False),
            Text("Add / Write / Remove / Unwrite", font=MONO, font_size=18, color=WHITE, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.45).to_edge(UP, buff=0.3)
        self.play(FadeIn(title), run_time=0.5)

        # 四个步骤标签，放在底部，随进度用 Circumscribe 圈选强调
        steps = VGroup()
        for label, col in (("①逐字提问", BLUE), ("②手写答案", TEAL),
                           ("③逐字删除", ORANGE), ("④擦除答案", GREY_B)):
            steps.add(Text(label, font=CN, font_size=17, color=col, warn_missing_font=False))
        steps.arrange(RIGHT, buff=0.55).to_edge(DOWN, buff=0.55)
        self.play(FadeIn(steps, shift=UP * 0.2), run_time=0.5)

        # ① 逐字提问
        question = Text("什么是勾股定理？", font=CN, font_size=40, color=YELLOW, warn_missing_font=False)
        question.shift(UP * 2.1)
        self.play(AddTextLetterByLetter(question, time_per_char=0.08), run_time=1.2)
        self.play(Circumscribe(steps[0], color=YELLOW, time_width=0.35, run_time=0.6))

        # ② 手写答案（公式走 MathTex，Write 按路径描绘）
        answer = MathTex("a^2 + b^2 = c^2", font_size=52, color=TEAL)
        answer.next_to(question, DOWN, buff=0.5)
        self.play(Write(answer, run_time=1.3))
        self.play(Circumscribe(steps[1], color=YELLOW, time_width=0.35, run_time=0.6))

        # ③ 逐字删除问题（从后往前，reverse_rate_function 默认 True）
        self.play(RemoveTextLetterByLetter(question, time_per_char=0.05), run_time=1.0)
        self.play(Circumscribe(steps[2], color=YELLOW, time_width=0.35, run_time=0.6))

        # ④ 擦除答案
        self.play(Unwrite(answer, run_time=0.9))
        self.play(Circumscribe(steps[3], color=YELLOW, time_width=0.35, run_time=0.6))

        note = VGroup(
            Text("AddTextLetterByLetter", font=MONO, font_size=16, color=BLUE, warn_missing_font=False),
            Text(" 与 ", font=CN, font_size=16, color=GREY_B, warn_missing_font=False),
            Text("RemoveTextLetterByLetter", font=MONO, font_size=16, color=ORANGE, warn_missing_font=False),
            Text(" 正好对称", font=CN, font_size=16, color=WHITE, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.1).next_to(steps, UP, buff=0.25)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(0.8)
