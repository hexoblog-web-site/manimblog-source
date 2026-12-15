# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> CutoutRectTriangle

from manim import *
class CutoutRectTriangle(Scene):
    """2.2 矩形中挖去一个三角形：所有顶点都显式给坐标。
    原文的 A/B/C/D/E/F 全是没有定义的变量，直接复制必然 NameError；
    这里按左上 A、右上 B、右下 C、左下 D 定义矩形，F 取上边一点、E 取右边一点，
    再把三角形 DFE 作为孔洞交给 Cutout。
    """
    def construct(self):
        kw = dict(font="STLiti")
        title = Text("2.2 矩形中挖去一个三角形", font_size=36, color=RED, **kw).to_edge(UP, buff=0.3)
        rule = Line(LEFT * 6.6, RIGHT * 6.6, color=BLUE_B, stroke_width=3).next_to(title, DOWN, buff=0.18)
        A, B = 2.6 * LEFT + 1.5 * UP, 2.6 * RIGHT + 1.5 * UP
        C, D = 2.6 * RIGHT + 1.5 * DOWN, 2.6 * LEFT + 1.5 * DOWN
        F = 2.6 * LEFT + 0.9 * RIGHT + 1.5 * UP
        E = 2.6 * RIGHT + 0.15 * UP
        main = Polygon(A, B, C, D)
        sub = Polygon(D, F, E)
        cut = Cutout(main, sub, fill_opacity=1, color=BLUE,
                     stroke_color=GREEN, stroke_width=4)
        marks = VGroup(*[Dot(p, radius=0.07, color=YELLOW) for p in (A, B, C, D, E, F)])
        labels = VGroup()
        for name, p, d in [("A", A, UL), ("B", B, UR), ("C", C, DR),
                           ("D", D, DL), ("E", E, RIGHT), ("F", F, UP)]:
            labels.add(Text(name, font_size=24, color=YELLOW, **kw).next_to(p, d, buff=0.14))
        note = Text("蓝绿部分为保留区域，黑色三角形 DFE 就是被挖掉的孔洞",
                    font_size=24, color=GREY_B, **kw).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(title), FadeIn(rule), run_time=0.7)
        self.play(FadeIn(cut), run_time=1.5)
        self.play(FadeIn(marks), FadeIn(labels), run_time=1.0)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(2.8)
