# -*- coding: utf-8 -*-
"""FocusOn：满屏遮罩收缩成一个点，不是相机缩放，也没有速度参数。"""
from manim import *


class FocusOnDemo(Scene):
    def construct(self):
        title = Text("聚光收束：遮罩收缩到焦点", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        sub = Text("FocusOn · Transform", font="Consolas",
                   font_size=18, color=GREY_B).next_to(title, DOWN, buff=0.12)
        blocks = VGroup(*[
            Square(side_length=0.7).set_fill(BLUE, 0.6).move_to(p)
            for p in [LEFT * 3 + DOWN, LEFT * 1.5 + UP * 0.5,
                      RIGHT * 1.5 + DOWN * 0.3, RIGHT * 3 + UP]
        ])
        self.add(title, sub, blocks)

        note = Text("默认：灰色遮罩，收缩到右上方块", font="STLiti",
                    font_size=19, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.3)
        self.play(FocusOn(blocks[3], run_time=2.6))
        self.wait(0.3)

        note2 = Text("opacity=0.5：收束后留一层灰", font="STLiti",
                     font_size=19, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeOut(note), run_time=0.2)
        self.play(FadeIn(note2), run_time=0.25)
        self.play(FocusOn(blocks[1], opacity=0.5, run_time=2.6))
        self.wait(0.3)

        note3 = Text("color=RED：换成红色遮罩", font="STLiti",
                     font_size=19, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeOut(note2), run_time=0.2)
        self.play(FadeIn(note3), run_time=0.25)
        self.play(FocusOn(blocks[0], color=RED, run_time=2.6))
        self.wait(0.4)
