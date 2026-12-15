# -*- coding: utf-8 -*-
"""099-3 buff 是边界间距（不是中心距）；center True/False 控制整体居中。"""
from manim import *


class BuffAndCenter(Scene):
    def construct(self):
        title = Text("buff 是边界间距，center 控制居中", font="STLiti",
                     font_size=29, color=WHITE).to_edge(UP, buff=0.42)

        # 三行不同 buff，不等尺寸方块，gap 恰好等于 buff
        rows = VGroup()
        for buff, color in [(0, RED), (0.3, GREEN), (0.8, BLUE)]:
            g = VGroup(
                Square(side_length=0.6, color=color).set_fill(color, opacity=0.4),
                Square(side_length=1.0, color=color).set_fill(color, opacity=0.4),
            )
            g.arrange(RIGHT, buff=buff)
            lab = Text("buff=%s" % buff, font="Consolas", font_size=16,
                       color=color)
            lab.next_to(g, LEFT, buff=0.3)
            rows.add(VGroup(lab, g))
        rows.arrange(DOWN, buff=0.38).move_to([0, 1.15, 0])

        note = Text("两个方块的空隙 = buff，与方块大小无关",
                    font="STLiti", font_size=18, color=TEAL
                    ).next_to(rows, DOWN, buff=0.25)

        # center 对照：两个三方块组，一组居中一组固定首位
        pair = VGroup()
        for c in (True, False):
            row = VGroup(*[
                Square(side_length=0.35, color=YELLOW).set_fill(YELLOW, opacity=0.5)
                for _ in range(3)
            ]).arrange(RIGHT, buff=0.15, center=c)
            lab = Text("center=%s" % c, font="Consolas", font_size=15,
                       color=GREY_B).next_to(row, RIGHT, buff=0.25)
            pair.add(VGroup(row, lab))
        pair.arrange(DOWN, buff=0.35).move_to([0, -1.85, 0])

        note2 = Text("center=False：第一个方块留在原点不挪动",
                     font="STLiti", font_size=17, color=GREY_A
                     ).next_to(pair, DOWN, buff=0.2)

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(rows), FadeIn(note), run_time=0.8)
        self.wait(0.6)
        self.play(FadeIn(pair), FadeIn(note2), run_time=0.6)
        self.wait(1.2)
