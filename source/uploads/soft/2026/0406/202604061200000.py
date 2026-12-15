# -*- coding: utf-8 -*-
# 中文字体与公式混排：用 TexTemplate 注入 ctex 宏包，解决中文+公式报错
# 渲染命令：manim -qh -r 1920,1080 --fps 60 20260406120000000.py ChineseFormulaFix

from manim import *

# 关键：自定义 Tex 模板，往导言区加入 ctex 宏包，让 MathTex 支持中文
cn_template = TexTemplate()
cn_template.add_to_preamble(r"\usepackage[UTF8]{ctex}")


class ChineseFormulaFix(Scene):
    def construct(self):
        # 标题（纯中文用 Text，走 Pango，不需要 LaTeX）
        title = Text("中文字体报错解决", font_size=56, color=BLUE)
        subtitle = Text("中文 + 公式混排的正确姿势", font_size=32, color=GREY_B)
        subtitle.next_to(title, DOWN, buff=0.4)
        self.play(Write(title), Write(subtitle))
        self.wait(0.5)
        self.play(
            title.animate.to_edge(UP),
            subtitle.animate.to_edge(UP).shift(DOWN * 0.6),
        )

        # 纯公式用 MathTex，无需 ctex
        formula = MathTex(r"E = mc^2", font_size=52, color=YELLOW)
        formula.move_to(UP * 0.8)
        self.play(Write(formula))
        self.wait(0.4)

        # 中文包裹在公式里：必须用带 ctex 的模板，否则报 Unicode character 错误
        mixed = MathTex(
            r"\text{圆的面积 } S = \pi r^2",
            font_size=48,
            tex_template=cn_template,
        )
        mixed.move_to(DOWN * 0.6)
        self.play(Write(mixed))
        self.wait(0.4)

        # 再用一个例子：中文标签 + 三角公式
        mixed2 = MathTex(
            r"\text{勾股定理 } a^2 + b^2 = c^2",
            font_size=44,
            color=GREEN,
            tex_template=cn_template,
        )
        mixed2.move_to(DOWN * 1.8)
        self.play(Write(mixed2))

        # 结论提示（Text 渲染中文，稳定）
        note = Text("TexTemplate + ctex → 不再报错", font_size=30, color=GREEN)
        note.to_edge(DOWN)
        self.play(Write(note))
        self.wait(2)
