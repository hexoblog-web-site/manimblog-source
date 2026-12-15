# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> ArcPolygonMissingArcs

from manim import *
class ArcPolygonMissingArcs(Scene):
    """2.5 只给两段不相连的圆弧时，ArcPolygonFromArcs 自动用直线补上缺口。
    同样注意 ArcBetweenPoints 必须显式给出 start 与 end 两个位置参数。
    """
    def construct(self):
        kw = dict(font="STLiti")
        title = Text("2.5 缺失圆弧时的多边形", font_size=36, color=RED, **kw).to_edge(UP, buff=0.3)
        rule = Line(LEFT * 6.6, RIGHT * 6.6, color=BLUE_B, stroke_width=3).next_to(title, DOWN, buff=0.18)
        A, B, C, D = UR, UL, DL, DR
        arc1 = ArcBetweenPoints(A, B, angle=PI / 6, color=BLUE, stroke_width=6)
        arc3 = ArcBetweenPoints(C, D, angle=PI / 2, color=YELLOW, stroke_width=6)
        poly = ArcPolygonFromArcs(arc1, arc3).scale(1.2).shift(DOWN * 0.25)
        caps = VGroup(
            Text("30 度", font_size=26, color=BLUE, **kw).next_to(poly, UP, buff=0.4),
            Text("90 度", font_size=26, color=YELLOW, **kw).next_to(poly, DOWN, buff=0.4),
            Text("自动补直线", font_size=24, color=WHITE, **kw).next_to(poly, LEFT, buff=0.45),
            Text("自动补直线", font_size=24, color=WHITE, **kw).next_to(poly, RIGHT, buff=0.45),
        )
        note = Text("弧不闭合时，缺口由白色直线自动连接，最终仍是闭合多边形",
                    font_size=24, color=GREY_B, **kw).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(title), FadeIn(rule), run_time=0.7)
        self.play(FadeIn(poly), run_time=1.5)
        self.play(LaggedStart(*[FadeIn(c) for c in caps], lag_ratio=0.2, run_time=1.0))
        self.play(FadeIn(note), run_time=0.6)
        self.wait(2.2)
