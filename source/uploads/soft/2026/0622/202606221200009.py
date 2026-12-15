# -*- coding: utf-8 -*-
"""238 支 1：棋盘格错觉 —— Rectangle 网格 + set_fill 交替上色 + 同时对比。0.22.1 实跑。"""
from manim import *
import numpy as np

config.background_color = WHITE

CN = "STLiti"
MONO = "Consolas"


class CheckerIllusion(Scene):
    """两块完全相同的灰色，放在黑白不同的格子上，看上去却一亮一暗。"""

    def construct(self):
        header = VGroup(
            Text("棋盘格错觉：", font=CN, font_size=28, color=TEAL_D),
            Text("Rectangle + set_fill + ReplacementTransform", font=MONO, font_size=17, color=TEAL_D),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.35)
        self.add(header)

        side = 0.72

        def make_checker(invert=False):
            grid = VGroup()
            for row in range(4):
                for col in range(4):
                    black = (row + col) % 2 == 1
                    if invert:
                        black = not black
                    cell = Rectangle(
                        height=side, width=side,
                        fill_color=BLACK if black else WHITE,
                        fill_opacity=1.0,
                        stroke_color=GREY_B, stroke_width=1,
                    )
                    cell.move_to(np.array([(col - 1.5) * side, (1.5 - row) * side, 0]))
                    grid.add(cell)
            return grid

        # 两块灰色的 Square 完全一样，分别压在 (1,1) 与 (1,2) 两格上
        def make_gray_pair():
            pair = VGroup()
            for col in (1, 2):
                sq = Square(side_length=side, fill_color=GREY, fill_opacity=1.0)
                sq.set_stroke(width=0)
                sq.move_to(np.array([(col - 1.5) * side, (1.5 - 1) * side, 0]))
                pair.add(sq)
            return pair

        cap = VGroup(
            Text("两块灰都是 ", font=CN, font_size=19, color=GOLD),
            Text("GREY", font=MONO, font_size=19, color=GOLD),
            Text("，周围格子一翻，明暗立刻对调", font=CN, font_size=19, color=GOLD),
        ).arrange(RIGHT, buff=0.06).to_edge(DOWN, buff=0.4)
        self.add(cap)

        checker_a = make_checker(False)
        grays = make_gray_pair()
        self.add(checker_a, grays)
        self.wait(1.2)

        # 棋盘黑白翻转：灰块不动，看起来却换了明暗
        checker_b = make_checker(True)
        self.play(ReplacementTransform(checker_a, checker_b), run_time=1.8)
        self.wait(1.2)

        checker_c = make_checker(False)
        self.play(ReplacementTransform(checker_b, checker_c), run_time=1.8)
        self.wait(0.8)
