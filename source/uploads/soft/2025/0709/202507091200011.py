# -*- coding: utf-8 -*-
"""157-3 key_map 的键是哈希值，写类名会被静默忽略。"""
from manim import *
from manim.animation.transform_matching_parts import (
    TransformMatchingShapes as TMS,
)


def code_block(lines, color=GREY_A, size=17):
    body = VGroup()
    step = 0.285
    for i, s in enumerate(lines):
        if not s.strip():
            continue
        n = len(s) - len(s.lstrip(" "))
        t = Text(s.strip(), font_size=size, color=color, font="Consolas")
        t.move_to([n * 0.17, -i * step, 0], aligned_edge=LEFT)
        body.add(t)
    return body


def card(lines, edge=GREY_D):
    body = code_block(lines)
    box = SurroundingRectangle(body, color=edge, buff=0.24,
                              corner_radius=0.10)
    box.set_fill(BLACK, opacity=0.35)
    return VGroup(box, body)


class KeyMapDemo(Scene):
    def construct(self):
        rows = [1.30, -0.70]
        xs = (-5.70, -2.50)

        title = Text("key_map 的键，是哈希不是类", font_size=30, color=WHITE)
        title.to_edge(UP, buff=0.36)

        # ---------- 第一次：用类名 ----------
        c1 = Circle(radius=0.48, color=BLUE).move_to([xs[0], rows[0], 0])
        s1 = Star(color=GREEN, outer_radius=0.54).move_to([xs[0], rows[1], 0])
        t1 = Triangle(color=BLUE, radius=0.66).move_to([xs[1], rows[0], 0])
        s2 = Star(color=GREEN, outer_radius=0.54).move_to([xs[1], rows[1], 0])
        keep1 = VGroup(c1.copy(), s1.copy()).set_opacity(0.24)

        head1 = Text("起点", font_size=17, color=GREY_B)
        head1.move_to([xs[0], 2.18, 0])
        head2 = Text("终点", font_size=17, color=GREY_B)
        head2.move_to([xs[1], 2.18, 0])

        cd1 = card([
            "key_map = {Circle: Triangle}",
            "a = TMS(src, tgt,",
            "        key_map=key_map)",
            "",
            "# Circle is a class, not a hash",
            "# -> this line does nothing",
            "len(a.animations)  # 3",
        ], edge=RED)
        cd1.move_to([3.45, 0.75, 0])

        self.play(FadeIn(title), run_time=0.5)
        self.play(
            FadeIn(c1, shift=RIGHT * 0.3), FadeIn(s1, shift=RIGHT * 0.3),
            FadeIn(t1, shift=RIGHT * 0.3), FadeIn(s2, shift=RIGHT * 0.3),
            FadeIn(head1), FadeIn(head2), FadeIn(cd1),
            run_time=1.0,
        )
        self.wait(0.7)

        self.play(
            FadeIn(keep1),
            TMS(VGroup(c1), VGroup(t1), key_map={Circle: Triangle}),
            TMS(VGroup(s1), VGroup(s2)),
            run_time=2.2,
        )
        self.wait(0.3)

        v1 = Text("圆淡出、三角淡入：和没写 key_map 一样", font_size=20,
                  color=ORANGE)
        v1.move_to([-3.05, -2.55, 0])
        self.play(FadeIn(v1, shift=UP * 0.15), run_time=0.6)
        self.wait(1.8)

        # ---------- 第二次：换成哈希 ----------
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)

        title2 = Text("把类换成哈希，才真的生效", font_size=30, color=WHITE)
        title2.to_edge(UP, buff=0.36)

        c2 = Circle(radius=0.48, color=BLUE).move_to([xs[0], rows[0], 0])
        s3 = Star(color=GREEN, outer_radius=0.54).move_to([xs[0], rows[1], 0])
        t2 = Triangle(color=BLUE, radius=0.66).move_to([xs[1], rows[0], 0])
        s4 = Star(color=GREEN, outer_radius=0.54).move_to([xs[1], rows[1], 0])
        keep2 = VGroup(c2.copy(), s3.copy()).set_opacity(0.24)

        cd2 = card([
            "key_map = {",
            "  TMS.get_mobject_key(c):",
            "  TMS.get_mobject_key(t),",
            "}",
            "a = TMS(src, tgt,",
            "        key_map=key_map)",
            "len(a.animations)  # 4",
        ], edge=TEAL_C)
        cd2.move_to([3.45, 0.75, 0])

        self.play(
            FadeIn(title2, shift=UP * 0.1),
            FadeIn(c2, shift=RIGHT * 0.3), FadeIn(s3, shift=RIGHT * 0.3),
            FadeIn(t2, shift=RIGHT * 0.3), FadeIn(s4, shift=RIGHT * 0.3),
            FadeIn(cd2),
            run_time=1.1,
        )
        self.wait(0.5)

        km = {
            TMS.get_mobject_key(c2): TMS.get_mobject_key(t2),
        }
        self.play(
            FadeIn(keep2),
            TMS(VGroup(c2), VGroup(t2), key_map=km),
            TMS(VGroup(s3), VGroup(s4)),
            run_time=2.4,
        )
        self.wait(0.3)

        v2 = Text("圆淡变成三角：多出一条 FadeTransformPieces", font_size=20,
                  color=TEAL_C)
        v2.move_to([-3.05, -2.55, 0])
        self.play(FadeIn(v2, shift=UP * 0.15), run_time=0.6)
        self.wait(2.0)
