# -*- coding: utf-8 -*-
"""046 场景4：样式 color/opacity/stroke_width + points 与 submobjects。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class StyleAndStructure(Scene):
    """样式三件套 + points/submobjects：VMobject 才有 set_fill/set_stroke。"""

    def construct(self):
        title = VGroup(
            Text("样式与结构", font=CN, font_size=30, color=BLUE_B),
            Text("  color / opacity / stroke_width / points", font=MONO, font_size=16, color=BLUE_B),
        ).arrange(RIGHT, buff=0.1).to_edge(UP, buff=0.35)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        # 左侧：三个不同样式的方块
        left_head = Text("样式三件套", font=CN, font_size=19, color=YELLOW).move_to(LEFT * 3.9 + UP * 2.3)
        b1 = Square(side_length=1.2, color=RED, stroke_width=8).move_to(LEFT * 5.5 + UP * 0.8)
        b2 = Square(side_length=1.2, color=BLUE, fill_opacity=0.6, stroke_width=2).move_to(LEFT * 3.9 + UP * 0.8)
        b3 = Square(side_length=1.2, color=GREEN, fill_opacity=0.2, stroke_width=1).move_to(LEFT * 2.3 + UP * 0.8)
        self.play(FadeIn(left_head), LaggedStart(*[FadeIn(b) for b in (b1, b2, b3)], lag_ratio=0.15), run_time=0.9)

        labs1 = VGroup(
            VGroup(Text("stroke_width=8", font=MONO, font_size=12, color=RED),
                   Text(" 仅描边", font=CN, font_size=12, color=RED)).arrange(RIGHT).next_to(b1, DOWN, buff=0.18),
            VGroup(Text("fill_opacity=.6", font=MONO, font_size=12, color=BLUE),
                   Text(" 填充", font=CN, font_size=12, color=BLUE)).arrange(RIGHT).next_to(b2, DOWN, buff=0.18),
            VGroup(Text("opacity=.2", font=MONO, font_size=12, color=GREEN),
                   Text(" 淡", font=CN, font_size=12, color=GREEN)).arrange(RIGHT).next_to(b3, DOWN, buff=0.18),
        )
        self.play(FadeIn(labs1), run_time=0.5)

        # 左侧说明
        lnote = VGroup(
            Text("set_fill / set_stroke 只属于 VMobject；", font=CN, font_size=14, color=GREY_A),
            Text("set_color", font=MONO, font_size=14, color=YELLOW),
            Text(" 与 ", font=CN, font_size=14, color=GREY_A),
            Text("set_opacity", font=MONO, font_size=14, color=YELLOW),
            Text(" 在两者上都有", font=CN, font_size=14, color=GREY_A),
        ).arrange(RIGHT, buff=0.03).move_to(LEFT * 3.9 + DOWN * 1.25)
        lnote2 = Text("实测 get_color() 返回 ManimColor，str() 得十六进制", font=CN, font_size=13,
                      color=GREY_A).move_to(LEFT * 3.9 + DOWN * 1.75)
        self.play(FadeIn(lnote), FadeIn(lnote2), run_time=0.6)

        # 右侧：points 与 submobjects
        right_head = Text("points 与 submobjects", font=CN, font_size=19, color=TEAL).move_to(RIGHT * 3.9 + UP * 2.3)
        demo_sq = Square(side_length=1.4, color=WHITE, stroke_width=2).move_to(RIGHT * 5.3 + UP * 0.7)
        demo_cir = Circle(radius=0.7, color=WHITE, stroke_width=2).move_to(RIGHT * 2.5 + UP * 0.7)
        pts = VGroup(*[Dot(p, radius=0.045, color=TEAL) for p in demo_sq.points[::2]])
        self.play(FadeIn(right_head), FadeIn(demo_sq), FadeIn(demo_cir), FadeIn(pts), run_time=0.9)

        rnote = VGroup(
            Text("Square.points 长度 16，Circle 32；", font=CN, font_size=14, color=GREY_A),
            Text("VGroup", font=MONO, font_size=14, color=TEAL),
            Text(" 自身 points 为 0，", font=CN, font_size=14, color=GREY_A),
            Text("submobjects", font=MONO, font_size=14, color=TEAL),
            Text(" 存子对象", font=CN, font_size=14, color=GREY_A),
        ).arrange(RIGHT, buff=0.03).move_to(RIGHT * 3.9 + DOWN * 1.05)
        rnote2 = VGroup(
            Text("Group(2).submobjects 长度 2；", font=CN, font_size=14, color=GREY_A),
            Text("get_num_points()", font=MONO, font_size=14, color=TEAL),
            Text(" 可查点数", font=CN, font_size=14, color=GREY_A),
        ).arrange(RIGHT, buff=0.03).move_to(RIGHT * 3.9 + DOWN * 1.55)
        self.play(FadeIn(rnote), FadeIn(rnote2), run_time=0.6)

        note = Text("一切可见的几何都落在 points 上；组合结构落在 submobjects 上", font=CN, font_size=16,
                    color=YELLOW).move_to(DOWN * 3.25)
        self.play(FadeIn(note, shift=UP * 0.08), run_time=0.6)
        self.wait(2.4)
