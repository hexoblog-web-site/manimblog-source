# -*- coding: utf-8 -*-
"""046 场景3：shift / move_to / scale / rotate 四种变换实测。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class Transforms(Scene):
    """变换：shift 相对、move_to 绝对、scale 缩放、rotate 旋转。"""

    def construct(self):
        title = VGroup(
            Text("四种变换", font=CN, font_size=30, color=BLUE_B),
            Text("  shift / move_to / scale / rotate", font=MONO, font_size=19, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.35)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        def card(meth, col, desc, demo, x, y):
            box = RoundedRectangle(corner_radius=0.14, width=6.0, height=2.5,
                                   stroke_color=col, stroke_width=2,
                                   fill_color=col, fill_opacity=0.06)
            head = Text(meth, font=MONO, font_size=16, color=col)
            head.move_to(box.get_top() + DOWN * 0.42 + LEFT * 1.35)
            sub = Text(desc, font=CN, font_size=14, color=WHITE)
            sub.move_to(box.get_top() + DOWN * 0.92 + LEFT * 1.35)
            demo.move_to(box.get_right() + LEFT * 1.15)
            return VGroup(box, head, sub, demo).move_to([x, y, 0])

        cards = VGroup(
            card("shift(RIGHT*3)", TEAL, "相对平移，中心加向量",
                 Square(side_length=1.0, color=TEAL, stroke_width=3), -3.3, 1.3),
            card("move_to([2,-1,0])", BLUE, "绝对定位到目标点",
                 Square(side_length=1.0, color=BLUE, stroke_width=3), 3.3, 1.3),
            card("scale(2)", PURPLE, "等比缩放，中心不变",
                 Square(side_length=1.35, color=PURPLE, stroke_width=3), -3.3, -1.4),
            card("rotate(PI/4)", ORANGE, "绕中心旋转",
                 Square(side_length=1.0, color=ORANGE, stroke_width=3).rotate(PI / 4), 3.3, -1.4),
        )
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in cards],
                              lag_ratio=0.15), run_time=1.3)
        self.wait(0.6)

        # 让第一张卡里的小方块真的平移一次
        d0 = cards[0][-1]
        self.play(d0.animate.shift(RIGHT * 0.3), run_time=0.45)
        self.play(d0.animate.shift(LEFT * 0.3), run_time=0.40)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=GREY_A),
            Text("scale(2)", font=MONO, font_size=15, color=PURPLE),
            Text(" 使 width 2→4；", font=CN, font_size=15, color=GREY_A),
            Text("rotate(PI/4)", font=MONO, font_size=15, color=ORANGE),
            Text(" 后包围盒宽 2.828", font=CN, font_size=15, color=GREY_A),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 3.5)
        self.play(FadeIn(note, shift=UP * 0.08), run_time=0.6)
        self.wait(2.4)
