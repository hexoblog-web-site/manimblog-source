# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> ChineseAndFormula

from manim import *

CN_FONT = "Microsoft YaHei"


class ChineseAndFormula(Scene):
    def construct(self):
        title = Text("函数的极限", font=CN_FONT, font_size=56)
        formula = MathTex(r"\lim_{x \to 0} \frac{\sin x}{x} = 1", font_size=64)
        note = Text("当 x 趋近于 0 时", font=CN_FONT, font_size=32)

        VGroup(title, formula, note).arrange(DOWN, buff=0.5)

        self.play(Write(title))
        self.play(Write(formula))
        self.play(FadeIn(note, shift=UP * 0.2))
        self.wait()
