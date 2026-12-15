# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> ArcPolygonAngle

from manim import *
class ArcPolygonAngle(Scene):
    """2.1 angle 统一设置每条边的弧度：值越大，边越向外鼓。
    ArcPolygon(*vertices) 返回的是可上屏的 VMobject，必须 add / play 才会显示；
    原文那样只调用不接住返回值，画面上什么也没有。
    """
    def construct(self):
        kw = dict(font="STLiti")
        title = Text("2.1 统一设置弧度 angle", font_size=36, color=RED, **kw).to_edge(UP, buff=0.3)
        rule = Line(LEFT * 6.6, RIGHT * 6.6, color=BLUE_B, stroke_width=3).next_to(title, DOWN, buff=0.18)
        verts = [UR, UL, DL, DR]
        specs = [(0, GREY_B, "angle = 0 度"), (60 * DEGREES, BLUE, "angle = 60 度"),
                 (120 * DEGREES, RED, "angle = 120 度")]
        group = VGroup()
        for ang, color, label in specs:
            poly = ArcPolygon(*verts, angle=ang, color=color, stroke_width=5,
                              fill_color=color, fill_opacity=0.22).scale(0.85)
            cap = Text(label, font_size=26, color=color, **kw)
            group.add(VGroup(poly, cap).arrange(DOWN, buff=0.42))
        group.arrange(RIGHT, buff=1.35).shift(DOWN * 0.45)
        note = Text("angle 越大边越向外弯，angle = 0 时退化成直线多边形",
                    font_size=24, color=GREY_B, **kw).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(title), FadeIn(rule), run_time=0.7)
        self.play(LaggedStart(*[FadeIn(g) for g in group], lag_ratio=0.3, run_time=1.5))
        self.play(FadeIn(note), run_time=0.6)
        self.wait(3.0)
