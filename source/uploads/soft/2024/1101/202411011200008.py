# -*- coding: utf-8 -*-
"""099-2 四个方向：RIGHT/LEFT/DOWN/UP，LEFT 不是'从右到左'那么简单。"""
from manim import *


class DirectionCompare(Scene):
    def construct(self):
        title = Text("direction：决定后一个对象站在哪一侧", font="STLiti",
                     font_size=29, color=WHITE).to_edge(UP, buff=0.42)

        specs = [
            ("RIGHT", RIGHT, TEAL),
            ("LEFT", LEFT, ORANGE),
            ("DOWN", DOWN, BLUE),
            ("RIGHT+DOWN", RIGHT + DOWN, RED),
        ]
        rows = VGroup()
        for code, direction, color in specs:
            boxes = VGroup(*[
                Square(side_length=0.5, color=color).set_fill(color, opacity=0.4)
                for _ in range(3)
            ])
            boxes.arrange(direction, buff=0.25, center=False)
            lab = Text(code, font="Consolas", font_size=17, color=color)
            lab.next_to(boxes, LEFT, buff=0.35)
            row = VGroup(lab, boxes)
            rows.add(row)
        rows.arrange(DOWN, buff=0.5).shift(DOWN * 0.2)

        note = Text("center=False：第一个方块固定在原点，方向决定第 2、3 个往哪排",
                    font="STLiti", font_size=17, color=GREY_A
                    ).to_edge(DOWN, buff=0.4)

        self.play(FadeIn(title), run_time=0.5)
        for row in rows:
            self.play(FadeIn(row), run_time=0.45)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.4)
