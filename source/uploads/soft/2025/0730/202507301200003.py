# -*- coding: utf-8 -*-
# FadeIn 的三个参数：默认原地淡入，shift / scale 只改“起点”
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> FadeInDemo

from manim import *


class FadeInDemo(Scene):
    def construct(self):
        title = Text("FadeIn：默认其实原地不动", font_size=34)
        title.to_edge(UP, buff=0.35)
        title.add_background_rectangle(opacity=0.85, buff=0.12)
        self.play(Write(title))
        self.bring_to_front(title)

        specs = [
            ("FadeIn(sq)", {}, BLUE, -4.4),
            ("shift=UP", {"shift": UP}, GREEN, 0.0),
            ("scale=0.5", {"scale": 0.5}, ORANGE, 4.4),
        ]
        squares, labels = VGroup(), VGroup()
        for text, kw, color, x in specs:
            sq = Square(side_length=1.5, color=color, stroke_width=5)
            sq.move_to([x, 0.55, 0])
            lab = Text(text, font_size=24, color=color)
            lab.move_to([x, 2.0, 0])
            squares.add(sq)
            labels.add(lab)

        self.play(*[Write(lab) for lab in labels], run_time=0.6)
        # 三支同时开跑，差别一眼可比
        self.play(*[FadeIn(sq, **kw) for sq, (_, kw, _, _) in zip(squares, specs)],
                  run_time=2.0)
        self.wait(0.4)

        # 绿色：shift=UP 的起点在下方一个单位，画虚影指出来
        ghost_g = DashedVMobject(Square(side_length=1.5).move_to([0, -0.95, 0]),
                                num_dashes=26)
        ghost_g.set_stroke(GREEN, opacity=0.75, width=2)
        tg = Text("起点：下方 1 个单位", font_size=19, color=GREEN)
        tg.move_to([0, -2.15, 0])

        # 橙色：scale=0.5 的起点是半尺寸，同样画虚影
        ghost_o = DashedVMobject(Square(side_length=0.75).move_to([4.4, 0.55, 0]),
                                 num_dashes=20)
        ghost_o.set_stroke(ORANGE, opacity=0.75, width=2)
        to = Text("起点 0.5×", font_size=19, color=ORANGE)
        to.move_to([4.4, -0.55, 0])

        self.play(Create(ghost_g), Write(tg), run_time=0.8)
        self.play(Create(ghost_o), Write(to), run_time=0.8)
        self.wait(0.4)

        note = Text("shift 让起点落在反方向，scale 让起点缩一圈；默认两者都不动",
                    font_size=23)
        note.to_edge(DOWN, buff=0.45)
        self.play(Write(note), run_time=1.0)
        self.wait(1.6)
