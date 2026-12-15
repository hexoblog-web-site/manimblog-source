# -*- coding: utf-8 -*-
"""157-5 Tex 匹配：键是 tex_string，{{ }} 决定拆不拆。"""
from manim import *


class TexMatch(Scene):
    def construct(self):
        title = Text("Tex 的键是字符串，必须一字不差", font_size=30, color=WHITE)
        title.to_edge(UP, buff=0.38)

        f3 = MathTex("{{a}}^2", "+", "{{b}}^2", "=", "{{c}}^2",
                     font_size=64).move_to([0, 1.35, 0])
        f4 = MathTex("{{a}}^2", "=", "{{c}}^2", "-", "{{b}}^2",
                     font_size=64).move_to([0, 1.35, 0])
        f5 = MathTex("{{b}}^2", "=", "{{c}}^2", "-", "{{a}}^2",
                     font_size=64).move_to([0, 1.35, 0])

        self.play(FadeIn(title), run_time=0.6)
        self.play(Write(f3), run_time=1.4)
        self.wait(0.6)

        parts = ["a", "^2", "+", "b", "^2", "=", "c", "^2"]
        chips = VGroup()
        for s in parts:
            t = Text(s, font_size=20, color=GREY_A, font="Consolas")
            box = SurroundingRectangle(t, color=GREY_D, buff=0.12,
                                      corner_radius=0.06)
            chips.add(VGroup(box, t))
        chips.arrange(RIGHT, buff=0.20).move_to([0, 0.15, 0])

        pline = Text("{{ }} 把公式切成 8 个 part，每个 part 的 tex_string 就是键",
                     font_size=21, color=GREY_B)
        pline.move_to([0, -0.75, 0])

        self.play(
            LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips],
                        lag_ratio=0.12),
            run_time=1.2,
        )
        self.play(FadeIn(pline), run_time=0.6)
        self.wait(1.0)

        self.play(TransformMatchingTex(f3, f4), run_time=2.0)
        self.wait(0.4)

        n1 = Text("只有 + 和 - 没匹配上，其余 part 都靠键飞过去", font_size=21,
                  color=TEAL_C)
        n1.move_to([0, -0.75, 0])
        self.play(FadeOut(chips), Transform(pline, n1), run_time=0.9)
        self.wait(1.2)

        self.play(TransformMatchingTex(f4, f5), run_time=2.0)
        n2 = Text("b 从中间挪到左边，靠的还是同一个键", font_size=21,
                  color=TEAL_C)
        n2.move_to([0, -0.75, 0])
        self.play(Transform(pline, n2), run_time=0.6)
        self.wait(1.6)

        # ---------- 不写 {{ }} 会怎样 ----------
        self.play(FadeOut(f5), FadeOut(pline), run_time=0.6)

        flat = MathTex("a^2+b^2=c^2", font_size=64).move_to([0, 1.15, 0])
        br = SurroundingRectangle(flat, color=RED, buff=0.20,
                                  corner_radius=0.08)
        one = Text("1 个 part，tex_string 是整串", font_size=22, color=RED)
        one.move_to([0, -0.55, 0])
        tip = Text("整串相同才算匹配：改一个字符，整段只能淡出淡入",
                   font_size=21, color=GREY_A)
        tip.to_edge(DOWN, buff=0.55)

        self.play(Write(flat), run_time=1.0)
        self.play(Create(br), FadeIn(one), run_time=0.8)
        self.play(FadeIn(tip, shift=UP * 0.12), run_time=0.6)
        self.wait(2.4)
