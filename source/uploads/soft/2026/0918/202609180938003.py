# -*- coding: utf-8 -*-
# 由 docs 文章代码块整理：可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> ChineseFormulaSplitDemo

from manim import *

class ChineseFormulaSplitDemo(Scene):
    def construct(self):
        title = Text("中文与公式拆开排", font="STLiti", font_size=40).to_edge(UP)
        self.play(Write(title), run_time=1.2)

        cn_title = Text("函数的极限", font="STLiti", font_size=40)
        formula = MathTex(r"\lim_{x \to 0} \frac{\sin x}{x} = 1", font_size=52)
        note = Text("当 x 趋近于 0 时", font="STLiti", font_size=26)
        group = VGroup(cn_title, formula, note).arrange(DOWN, buff=0.5).shift(DOWN * 0.4)

        self.play(Write(cn_title), run_time=1.0)
        self.play(Write(formula), run_time=1.5)
        self.play(FadeIn(note, shift=UP * 0.2), run_time=1.0)
        self.wait(1.5)
