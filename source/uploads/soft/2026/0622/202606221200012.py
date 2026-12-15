# -*- coding: utf-8 -*-
"""238 支 2：平行线错觉 —— Line 等长阵列 + Polygon 透视框，斜边翻转错觉反向。0.22.1 实跑。"""
from manim import *
import numpy as np

config.background_color = WHITE

CN = "STLiti"
MONO = "Consolas"


class ParallelLineIllusion(Scene):
    """五条横线严格等长；加上收缩的透视框，大脑按"远近"读出长短差异。"""

    def construct(self):
        header = VGroup(
            Text("平行线错觉：", font=CN, font_size=28, color=PURPLE_D),
            Text("Line + Polygon", font=MONO, font_size=20, color=PURPLE_D),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.35)
        self.add(header)

        # 5 条等长横线，长度全部是 2.6
        bars = VGroup()
        for i, y in enumerate(np.linspace(-1.5, 1.5, 5)):
            bar = Line(LEFT * 1.3 + UP * y, RIGHT * 1.3 + UP * y,
                       color=BLUE_D if i % 2 == 0 else RED, stroke_width=4)
            bars.add(bar)

        def make_rails(up_narrow=True):
            """梯形透视框：上窄下宽（默认）或上宽下窄。"""
            if up_narrow:
                verts = [DOWN * 2 + LEFT * 2.5, UP * 2 + LEFT * 0.45,
                         UP * 2 + RIGHT * 0.45, DOWN * 2 + RIGHT * 2.5]
            else:
                verts = [UP * 2 + LEFT * 2.5, DOWN * 2 + LEFT * 0.45,
                         DOWN * 2 + RIGHT * 0.45, UP * 2 + RIGHT * 2.5]
            return Polygon(*verts, color=TEAL_D, fill_opacity=0,
                           stroke_width=4, stroke_color=TEAL_D)

        cap = VGroup(
            Text("五条横线都是 ", font=CN, font_size=18, color=GOLD),
            Text("2.6", font=MONO, font_size=18, color=GOLD),
            Text(" 长；斜框一加，透视感骗过眼睛", font=CN, font_size=18, color=GOLD),
        ).arrange(RIGHT, buff=0.06).to_edge(DOWN, buff=0.4)
        self.add(cap)

        self.play(Create(bars), run_time=1.6)
        rails_a = make_rails(True)
        self.play(Create(rails_a), run_time=1.4)
        self.wait(1.2)

        rails_b = make_rails(False)
        self.play(ReplacementTransform(rails_a, rails_b), run_time=1.8)
        self.wait(1.2)

        rails_c = make_rails(True)
        self.play(ReplacementTransform(rails_b, rails_c), run_time=1.8)
        self.wait(0.8)
