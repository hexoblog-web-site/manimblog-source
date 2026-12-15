# -*- coding: utf-8 -*-
"""159-5 Restore：save_state 只留一份，Restore 反复回到它。"""
from manim import *


class RestoreDemo(Scene):
    def construct(self):
        hexa = RegularPolygon(n=6, color=BLUE, stroke_width=7).scale(1.2)
        self.add(hexa)
        t1 = Text("正六边形：先存一份状态", font_size=25, color=BLUE)
        t1.to_edge(UP, buff=0.5)
        self.play(FadeIn(t1), run_time=0.6)
        hexa.save_state()
        self.wait(1.0)

        star = Star(color=RED, stroke_width=6).scale(1.5)
        t2 = Text("Transform 成星形", font_size=25, color=RED)
        t2.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(t2), run_time=0.4)
        self.play(Transform(hexa, star), run_time=1.6)
        self.wait(0.8)

        t3 = Text("Restore：一步回到六边形", font_size=25, color=GREEN)
        t3.to_edge(DOWN, buff=0.5)
        self.play(Transform(t2, t3), run_time=0.4)
        self.play(Restore(hexa), run_time=1.3)
        self.wait(1.0)

        # 再来一串属性变换，仍然能回同一个存档
        t4 = Text("再折腾一轮：变色、移动、放大、旋转", font_size=23,
                  color=YELLOW)
        t4.to_edge(DOWN, buff=0.5)
        self.play(Transform(t2, t4), run_time=0.4)
        self.play(hexa.animate.set_fill(YELLOW, 0.6).set_stroke(YELLOW),
                  run_time=0.9)
        self.play(hexa.animate.shift(RIGHT * 2.2).scale(1.6), run_time=0.9)
        self.play(hexa.animate.rotate(PI * 0.6), run_time=0.9)
        self.wait(0.7)

        t5 = Text("Restore 又一次回同一个存档", font_size=24, color=GREEN)
        t5.to_edge(DOWN, buff=0.5)
        back = Text("位置、大小、颜色全回到存档时刻", font_size=23, color=GREEN)
        back.to_edge(UP, buff=0.5)
        self.play(Transform(t2, t5), Transform(t1, back), run_time=0.4)
        self.play(Restore(hexa), run_time=1.4)
        self.wait(1.6)
