# -*- coding: utf-8 -*-
"""157-2 key 由点集决定：换位置换大小不换 key，转个角度就换。"""
from manim import *
from manim.animation.transform_matching_parts import (
    TransformMatchingShapes as TMS,
)


def code(text, color=GREY_A, size=19):
    return Text(text, font_size=size, color=color, font="Consolas")


class KeyRule(Scene):
    def construct(self):
        title = Text("key 只认点集，不认名字", font_size=32, color=WHITE)
        title.to_edge(UP, buff=0.40)

        c_small = Circle(radius=0.45, color=BLUE).move_to([-4.9, 1.45, 0])
        c_big = Circle(radius=1.25, color=BLUE).move_to([0.30, 1.45, 0])

        sq = Square(side_length=0.9, color=RED).move_to([-4.9, -1.35, 0])
        sq_rot = Square(side_length=0.9, color=RED)
        sq_rot.rotate(PI / 4).move_to([0.30, -1.35, 0])

        l1 = code("Circle(r=0.45)", GREY_B).move_to([-4.9, 0.55, 0])
        l2 = code("Circle(r=1.25)", GREY_B).move_to([0.30, -0.30, 0])
        l3 = code("Square()", GREY_B).move_to([-4.9, -2.25, 0])
        l4 = code("Square().rotate(PI/4)", GREY_B).move_to([0.30, -2.25, 0])

        ghost1 = c_big.copy().set_opacity(0.18)
        ghost2 = sq_rot.copy().set_opacity(0.18)
        keep1 = c_small.copy().set_opacity(0.26)
        keep2 = sq.copy().set_opacity(0.26)

        self.play(FadeIn(title), run_time=0.6)
        self.play(
            FadeIn(c_small, shift=RIGHT * 0.3),
            FadeIn(sq, shift=RIGHT * 0.3),
            FadeIn(ghost1), FadeIn(ghost2),
            FadeIn(l1), FadeIn(l3),
            run_time=1.0,
        )
        self.play(FadeIn(l2), FadeIn(l4), run_time=0.5)
        self.wait(0.8)

        a1 = TMS(VGroup(c_small), VGroup(c_big))
        a2 = TMS(VGroup(sq), VGroup(sq_rot))
        self.play(FadeOut(ghost1), FadeOut(ghost2), FadeIn(keep1),
                  FadeIn(keep2), a1, a2, run_time=2.3)
        self.wait(0.4)

        v1 = Text("key 相同 → 匹配", font_size=22, color=TEAL_C)
        v1.move_to([4.35, 1.45, 0])
        v2 = Text("key 不同 → 不匹配", font_size=22, color=ORANGE)
        v2.move_to([4.35, -1.35, 0])
        self.play(FadeIn(v1, shift=LEFT * 0.2), FadeIn(v2, shift=LEFT * 0.2),
                  run_time=0.8)
        self.wait(0.6)

        note = Text("换位置、换大小不换 key；转个角度、改个点数就换 key",
                    font_size=23, color=GREY_A)
        note.to_edge(DOWN, buff=0.42)
        self.play(FadeIn(note, shift=UP * 0.15), run_time=0.6)
        self.wait(2.2)
