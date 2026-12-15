# -*- coding: utf-8 -*-
"""238 支 0：同心圆错觉 —— Circle + VGroup 极坐标布阵 + ReplacementTransform 换参照。0.22.1 实跑。"""
from manim import *
import numpy as np

config.background_color = WHITE

CN = "STLiti"
MONO = "Consolas"


class ConcentricIllusion(Scene):
    """中心圆半径从头到尾不变，变的只是周围那一圈圆的尺寸。"""

    def construct(self):
        header = VGroup(
            Text("同心圆错觉：", font=CN, font_size=28, color=BLUE_D),
            Text("Circle + VGroup + ReplacementTransform", font=MONO, font_size=18, color=BLUE_D),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.35)
        self.add(header)

        def make_group(radius, distance, n=8):
            """造一组：1 个橙圆 + n 个环绕蓝圆；半径 radius 恒为 0.48。"""
            core = Circle(radius=0.48, color=ORANGE, fill_opacity=1)
            core.set_stroke(width=0)
            group = VGroup(core)
            for i in range(n):
                angle = i * TAU / n
                c = Circle(radius=radius, color=BLUE_D, fill_opacity=1)
                c.set_stroke(width=0)
                offset = distance * np.array([np.cos(angle), np.sin(angle), 0])
                c.move_to(offset)
                group.add(c)
            return group

        cap_small = VGroup(
            Text("小圆环绕 → ", font=CN, font_size=19, color=GOLD),
            Text("r = 0.48", font=MONO, font_size=19, color=GOLD),
            Text(" 看起来偏大", font=CN, font_size=19, color=GOLD),
        ).arrange(RIGHT, buff=0.06).to_edge(DOWN, buff=0.4)
        cap_large = VGroup(
            Text("大圆环绕 → ", font=CN, font_size=19, color=GOLD),
            Text("r = 0.48", font=MONO, font_size=19, color=GOLD),
            Text(" 同一个圆却偏小", font=CN, font_size=19, color=GOLD),
        ).arrange(RIGHT, buff=0.06).to_edge(DOWN, buff=0.4)

        a_group = make_group(0.13, 0.72)
        self.add(a_group, cap_small)
        self.wait(1.0)

        b_group = make_group(0.64, 1.6)
        self.play(ReplacementTransform(a_group, b_group),
                  FadeOut(cap_small), FadeIn(cap_large), run_time=2.0)
        self.wait(1.2)

        # 反向切换要用全新造的组：Transform 会改写源对象，拿旧组会"换了个寂寞"
        a_again = make_group(0.13, 0.72)
        self.play(ReplacementTransform(b_group, a_again),
                  FadeOut(cap_large), FadeIn(cap_small), run_time=2.0)
        self.wait(0.8)
