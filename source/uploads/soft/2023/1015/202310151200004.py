# -*- coding: utf-8 -*-
"""010-S0：第一个 Scene 从零写（class + construct + self.play）。0.22.1 实跑。"""
from manim import *

CN = "STLiti"      # 中文一律 STLiti
MONO = "Consolas"  # 英文 / 代码一律 Consolas


class FirstSceneFromZero(Scene):
    """从零搭出最小 Scene：继承 Scene、写 construct、用 self.play 播第一个动画。"""

    def construct(self):
        title = VGroup(
            Text("第一个 Scene：从零写", font=CN, font_size=30, color=BLUE_B),
            Text("  class + construct + self.play", font=MONO, font_size=18, color=GRAY_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.42)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.6)

        card = RoundedRectangle(
            corner_radius=0.16, height=3.3, width=11.6,
            color=BLUE, fill_color=BLUE_E, fill_opacity=0.25, stroke_width=2,
        ).shift(DOWN * 0.25)
        self.play(Create(card), run_time=0.5)

        lines = [
            (0, "from manim import *", GREEN_B),
            (1, "class FirstProject(Scene):", YELLOW_B),
            (2, "    def construct(self):", TEAL_B),
            (3, '        self.play(Write(Text("Hello")))', BLUE_B),
        ]
        written = []
        for indent, code, col in lines:
            t = Text(code, font=MONO, font_size=21, color=col)
            t.move_to(card.get_center() + UP * (1.05 - indent * 0.72))
            written.append(t)
            self.play(Write(t), run_time=0.55)

        self.play(written[1].animate.set_color(RED), run_time=0.4)
        self.play(written[2].animate.set_color(RED), run_time=0.4)
        self.play(written[3].animate.set_color(RED), run_time=0.4)

        note = VGroup(
            Text("三件套：", font=CN, font_size=16, color=YELLOW_B),
            Text("class", font=MONO, font_size=16, color=YELLOW_B),
            Text(" 继承 ", font=CN, font_size=16, color=YELLOW_B),
            Text("Scene", font=MONO, font_size=16, color=YELLOW_B),
            Text(" · ", font=CN, font_size=16, color=YELLOW_B),
            Text("construct", font=MONO, font_size=16, color=YELLOW_B),
            Text(" 写流程 · ", font=CN, font_size=16, color=YELLOW_B),
            Text("self.play", font=MONO, font_size=16, color=YELLOW_B),
            Text(" 播动画", font=CN, font_size=16, color=YELLOW_B),
        ).arrange(RIGHT, buff=0.05).to_edge(DOWN, buff=0.32)
        self.play(FadeIn(note, shift=UP * 0.12), run_time=0.6)
        self.wait(1.5)
