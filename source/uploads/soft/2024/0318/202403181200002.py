# -*- coding: utf-8 -*-
"""046 场景0：Mobject 家族与几何属性 width/height/radius。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class MobjectSize(Scene):
    """Mobject 家族：Mobject/VMobject 继承链 + width/height/radius 实测。"""

    def construct(self):
        title = VGroup(
            Text("Mobject", font=MONO, font_size=32, color=BLUE_B),
            Text(" 家族与尺寸", font=CN, font_size=28, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.35)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        # 继承链
        chain = VGroup(
            Text("继承链：", font=CN, font_size=16, color=GREY_A),
            Text("Mobject → VMobject → Square / Circle / VGroup",
                 font=MONO, font_size=15, color=TEAL),
        ).arrange(RIGHT, buff=0.08).move_to(UP * 2.55)
        self.play(FadeIn(chain), run_time=0.6)

        # 三个示例形状，实测尺寸
        sq = Square(side_length=2, color=YELLOW, stroke_width=4)
        cir = Circle(radius=1.2, color=RED, stroke_width=4)
        rec = Rectangle(width=3.2, height=1.0, color=TEAL, stroke_width=4)
        shapes = VGroup(sq, cir, rec).arrange(RIGHT, buff=0.9).shift(DOWN * 0.25)
        self.play(LaggedStart(*[FadeIn(s) for s in shapes], lag_ratio=0.15), run_time=1.0)

        labs = VGroup(
            VGroup(Text("width=2", font=MONO, font_size=13, color=YELLOW),
                   Text(" height=2", font=MONO, font_size=13, color=YELLOW)
                   ).arrange(RIGHT).next_to(sq, DOWN, buff=0.2),
            VGroup(Text("radius=1.2", font=MONO, font_size=13, color=RED),
                   Text(" width=2.4", font=MONO, font_size=13, color=RED)
                   ).arrange(RIGHT).next_to(cir, DOWN, buff=0.2),
            VGroup(Text("width=3.2", font=MONO, font_size=13, color=TEAL),
                   Text(" height=1", font=MONO, font_size=13, color=TEAL)
                   ).arrange(RIGHT).next_to(rec, DOWN, buff=0.2),
        )
        self.play(FadeIn(labs), run_time=0.6)

        note = VGroup(
            Text("width / height 是 property，不是方法；", font=CN, font_size=16, color=GREY_A),
            Text("radius=1.2", font=MONO, font_size=16, color=RED),
            Text(" 的圆，直径正好 ", font=CN, font_size=16, color=GREY_A),
            Text("2×radius", font=MONO, font_size=16, color=RED),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 2.75)
        self.play(FadeIn(note, shift=UP * 0.08), run_time=0.6)
        self.wait(2.4)
