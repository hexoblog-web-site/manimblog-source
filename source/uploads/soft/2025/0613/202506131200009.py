# -*- coding: utf-8 -*-
"""151-3 实证：Polygon 按给定顶点顺序连边，乱序会自交。"""
from manim import *


class PolygonOrder(Scene):
    def construct(self):
        title = Text("Polygon 的顶点顺序就是连边顺序", font_size=29, color=WHITE)
        title.to_edge(UP, buff=0.38)

        def make_panel(cx, label, order):
            w, h = 3.9, 2.6
            tr = np.array([cx + w / 2, 0.45 + h / 2, 0])
            tl = np.array([cx - w / 2, 0.45 + h / 2, 0])
            bl = np.array([cx - w / 2, 0.45 - h / 2, 0])
            br = np.array([cx + w / 2, 0.45 - h / 2, 0])
            pts = [tr, tl, bl, br] if order == "ok" else [tr, bl, tl, br]

            poly = Polygon(*pts)
            poly.set_fill(BLUE_D, opacity=0.55)
            poly.set_stroke(YELLOW_B, width=3)

            dots = VGroup()
            tags = VGroup()
            for i, p in enumerate(pts):
                d = Dot(p, radius=0.09, color=WHITE)
                d.set_z_index(5)
                tag = Text(str(i + 1), font_size=17, color=WHITE)
                tag.move_to(p + np.array([0.0, 0.26, 0.0]))
                tag.set_z_index(6)
                dots.add(d)
                tags.add(tag)

            head = Text(label, font_size=21,
                        color=GREEN_B if order == "ok" else RED_B)
            head.move_to([cx, 2.55, 0])
            return VGroup(head, poly, dots, tags)

        left = make_panel(-3.25, "顺序 1→2→3→4：正常闭合", "ok")
        right = make_panel(3.25, "顺序 1→2→3→4：边交叉", "bad")

        note = Text(
            "Polygram.__init__：start_new_path(第 1 点) → add_points_as_corners(其余点 + 第 1 点)",
            font_size=17,
            color=GREY_A,
        )
        note.move_to([0, -2.65, 0])

        tip = Text("同样的 4 个点，换个顺序，填充区域就变了",
                   font_size=19, color=YELLOW_B)
        tip.move_to([0, -3.20, 0])

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(left[0], right[0]), run_time=0.5)
        self.play(Create(left[1]), Create(right[1]), run_time=1.8)
        self.play(FadeIn(left[2], left[3], right[2], right[3]), run_time=0.6)
        self.play(FadeIn(note, tip), run_time=0.6)
        self.wait(1.2)
