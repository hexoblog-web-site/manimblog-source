# -*- coding: utf-8 -*-
# 基向量：get_basis_vectors 与 get_basis_vector_labels
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> BasisVectorDemo

from manim import *


class BasisVectorDemo(VectorScene):
    def construct(self):
        self.plane = self.add_plane(animate=False)
        title = Text("基向量：î 与 ĵ", font_size=32)
        title.to_edge(UP, buff=0.3)
        title.add_background_rectangle(opacity=0.85, buff=0.12)
        self.play(Write(title))
        self.bring_to_front(title)

        # 笔触宽度由实例属性决定，改它再取基向量即可加粗
        self.basis_vector_stroke_width = 10
        basis = self.get_basis_vectors()
        self.play(GrowArrow(basis[0]), GrowArrow(basis[1]))

        # 标签默认贴着轴走，会压住轴线，取出来自己挪更清楚
        labs = self.get_basis_vector_labels(at_tip=True)
        for lab in labs:
            lab.scale(1.4)
        labs[0].next_to([1, 0, 0], DOWN, buff=0.28)
        labs[1].next_to([0, 1, 0], LEFT, buff=0.16)
        self.play(Write(labs))

        # 任一向量都能写成 x·î + y·ĵ
        v = self.add_vector([2.5, 1.5], color=YELLOW, stroke_width=8)
        h = DashedLine(ORIGIN, [2.5, 0, 0], color=ORANGE, stroke_width=5)
        k = DashedLine([2.5, 0, 0], [2.5, 1.5, 0], color=ORANGE, stroke_width=5)
        self.play(Create(h), Create(k))
        note = Text("v = 2.5·î + 1.5·ĵ", font_size=26, color=YELLOW)
        note.to_corner(DL, buff=0.55).shift(RIGHT * 0.2)
        self.play(Write(note), run_time=1.0)
        self.wait(1.2)
