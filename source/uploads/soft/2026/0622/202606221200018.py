# -*- coding: utf-8 -*-
"""238 支 4：综合 —— 同心圆 / 棋盘格 / 平行线三错觉轮播，归纳"几何不变、只换上下文"。0.22.1 实跑。"""
from manim import *
import numpy as np

config.background_color = WHITE

CN = "STLiti"
MONO = "Consolas"


class IllusionShowcase(Scene):
    """把前面三类错觉放一起：变的从来不是几何本身，而是它周围的环境。"""

    def construct(self):
        header = VGroup(
            Text("综合：三类错觉的共同套路", font=CN, font_size=28, color=BLUE_D),
            Text("Circle / Rectangle / Line + VGroup", font=MONO, font_size=17, color=BLUE_D),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.35)
        self.add(header)

        def make_concentric():
            g = VGroup()
            core = Circle(radius=0.48, color=ORANGE, fill_opacity=1)
            core.set_stroke(width=0)
            g.add(core)
            for i in range(8):
                a = i * TAU / 8
                c = Circle(radius=0.13, color=BLUE_D, fill_opacity=1)
                c.set_stroke(width=0)
                c.move_to(0.72 * np.array([np.cos(a), np.sin(a), 0]))
                g.add(c)
            return g

        def make_checker():
            g = VGroup()
            side = 0.6
            for row in range(4):
                for col in range(4):
                    black = (row + col) % 2 == 1
                    cell = Rectangle(
                        height=side, width=side,
                        fill_color=BLACK if black else WHITE, fill_opacity=1.0,
                        stroke_color=GREY_B, stroke_width=1,
                    )
                    cell.move_to(np.array([(col - 1.5) * side, (1.5 - row) * side, 0]))
                    g.add(cell)
            for col in (1, 2):
                sq = Square(side_length=side, fill_color=GREY, fill_opacity=1.0)
                sq.set_stroke(width=0)
                sq.move_to(np.array([(col - 1.5) * side, 0, 0]))
                g.add(sq)
            return g

        def make_parallel():
            g = VGroup()
            for i, y in enumerate(np.linspace(-1.3, 1.3, 5)):
                bar = Line(LEFT * 1.1 + UP * y, RIGHT * 1.1 + UP * y,
                           color=BLUE_D if i % 2 == 0 else RED, stroke_width=4)
                g.add(bar)
            verts = [DOWN * 1.8 + LEFT * 2.2, UP * 1.8 + LEFT * 0.4,
                     UP * 1.8 + RIGHT * 0.4, DOWN * 1.8 + RIGHT * 2.2]
            rail = Polygon(*verts, color=TEAL_D, fill_opacity=0,
                           stroke_width=4, stroke_color=TEAL_D)
            g.add(rail)
            return g

        cap = VGroup(
            Text("几何没变，", font=CN, font_size=19, color=GOLD),
            Text("context", font=MONO, font_size=19, color=GOLD),
            Text(" 换了，判断就变了", font=CN, font_size=19, color=GOLD),
        ).arrange(RIGHT, buff=0.06).to_edge(DOWN, buff=0.4)

        trio = [make_concentric(), make_checker(), make_parallel()]
        names = ["同心圆", "棋盘格", "平行线"]
        for obj, name in zip(trio, names):
            label = Text(name, font=CN, font_size=24, color=PURPLE_D).to_edge(UP, buff=0.95)
            self.play(FadeIn(obj), FadeIn(label), run_time=0.8)
            self.wait(1.4)
            self.play(FadeOut(obj), FadeOut(label), run_time=0.6)

        mini = VGroup(*[obj.copy().scale(0.42) for obj in trio])
        mini.arrange(RIGHT, buff=0.5).shift(DOWN * 0.1)
        self.play(FadeIn(mini), FadeIn(cap), run_time=1.0)
        self.wait(1.6)
