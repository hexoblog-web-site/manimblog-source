# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> Demo

from manim import *

FONT = "STLiti"


class Demo(Scene):
    def construct(self):
        head = Text("公式排序前后", font=FONT, font_size=36, color=YELLOW).to_edge(UP, buff=0.5)
        bar = Line(LEFT * 6.6, RIGHT * 6.6, color=BLUE).next_to(head, DOWN, buff=0.12)
        self.play(FadeIn(head), Create(bar), run_time=0.6)
        t1 = MathTex("c", ">", "a", ">", "b")
        t2 = MathTex("c", ">", "a", ">", "b")
        t2.sort(submob_func=lambda m: m.tex_string).arrange(RIGHT, buff=0.18)
        r1 = VGroup(Text("排序前：", font=FONT, font_size=32), t1).arrange(RIGHT, buff=0.9)
        r2 = VGroup(Text("排序后：", font=FONT, font_size=32), t2).arrange(RIGHT, buff=0.9)
        VGroup(r1, r2).arrange(DOWN, buff=1.0).shift(DOWN * 0.3)
        self.play(FadeIn(r1), run_time=0.9)
        self.play(LaggedStart(*[FadeIn(p) for p in t2], lag_ratio=0.25),
                  FadeIn(r2[0]), run_time=1.5)
        self.wait(2.6)
