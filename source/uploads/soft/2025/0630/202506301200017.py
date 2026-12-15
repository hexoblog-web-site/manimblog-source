# -*- coding: utf-8 -*-
"""155-5 子类化时 super().setup() 不能省：基类准备的属性才能用。"""
from manim import *


class PreparedScene(Scene):
    def setup(self):
        super().setup()
        self.palette = [BLUE, TEAL_C, ORANGE]
        self.origin = "基类 setup()"


class SubclassSetup(PreparedScene):
    def setup(self):
        super().setup()
        self.extra = "子类 setup()"
        print("[setup]", self.origin, "+", self.extra)

    def construct(self):
        title = Text("子类化 Scene：记得 super().setup()",
                     font_size=32, color=WHITE)
        title.to_edge(UP, buff=0.38)

        a = RoundedRectangle(corner_radius=0.12, width=5.2, height=2.6,
                             stroke_color=BLUE_B, stroke_width=2.5,
                             fill_color=BLUE_B, fill_opacity=0.08)
        a.move_to([-3.2, 0.15, 0])
        b = RoundedRectangle(corner_radius=0.12, width=5.2, height=2.6,
                             stroke_color=ORANGE, stroke_width=2.5,
                             fill_color=ORANGE, fill_opacity=0.08)
        b.move_to([3.2, 0.15, 0])

        ha = Text("基类 PreparedScene", font_size=21, color=BLUE_B)
        ha.move_to([-3.2, 1.10, 0])
        ca = Text("super().setup()", font="Consolas", font_size=19,
                  color=WHITE)
        ca.move_to([-3.2, 0.42, 0])
        da = Text("self.palette = [...]", font="Consolas", font_size=17,
                  color=GREY_A)
        da.move_to([-3.2, -0.10, 0])
        sa = Text(self.origin, font_size=17, color=GREY_B)
        sa.move_to([-3.2, -0.72, 0])

        hb = Text("子类 SubclassSetup", font_size=21, color=ORANGE)
        hb.move_to([3.2, 1.10, 0])
        cb = Text("super().setup()", font="Consolas", font_size=19,
                  color=YELLOW)
        cb.move_to([3.2, 0.42, 0])
        db = Text("self.extra = '...'", font="Consolas", font_size=17,
                  color=GREY_A)
        db.move_to([3.2, -0.10, 0])
        sb = Text(self.extra, font_size=17, color=GREY_B)
        sb.move_to([3.2, -0.72, 0])

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(a), FadeIn(b), run_time=0.7)
        self.play(FadeIn(ha), FadeIn(hb), run_time=0.5)
        self.play(FadeIn(ca), FadeIn(cb), run_time=0.6)
        self.play(FadeIn(da), FadeIn(db), run_time=0.6)
        self.play(FadeIn(sa), FadeIn(sb), run_time=0.5)

        dots = VGroup(*[
            Circle(radius=0.30, color=c, fill_color=c, fill_opacity=0.85)
            for c in self.palette
        ]).arrange(RIGHT, buff=0.45).move_to([0, -2.35, 0])
        cap = Text("这三个颜色取自基类的 self.palette",
                   font_size=19, color=GREY_A)
        cap.move_to([0, -3.05, 0])
        self.play(LaggedStart(*[GrowFromCenter(d) for d in dots],
                              lag_ratio=0.2), run_time=1.0)
        self.play(FadeIn(cap), run_time=0.5)
        self.wait(1.2)
