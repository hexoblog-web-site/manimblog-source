# -*- coding: utf-8 -*-
"""动画参数写在方法前面与写在后面的对比。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"
BLUE = "#6d8aff"
RED = "#ff6b6b"
MINT = "#5ee0b0"
DIM = "#8a93b0"
BG = "#0d1018"


def head(cn, en):
    t = Text(cn, font=CN, font_size=27).to_edge(UP)
    s = Text(en, font=MONO, font_size=15, color=BLUE)
    s.next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font=CN, font_size=20, color=BLUE).to_edge(DOWN)


class AnimateArgsPlace(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(head("动画参数，写在方法前面",
                      ".animate(run_time=1.4)  /  .animate.shift(UP)(run_time=1.4)"))

        x0, x1 = -4.10, 3.60
        tracks = []
        for y, color in ((1.45, MINT), (-1.35, RED)):
            tr = DashedVMobject(
                Line([x0, y, 0], [x1, y, 0], stroke_width=2,
                     color="#39415c"), num_dashes=42)
            tracks.append(tr)
            self.add(tr)
        self.add(*tracks)

        good = Square(0.72, fill_color=BLUE, fill_opacity=0.9,
                      stroke_width=0).move_to([x0, 1.45, 0])
        bad = Square(0.72, fill_color=RED, fill_opacity=0.55,
                     stroke_width=0).move_to([x0, -1.35, 0])

        tag_ok = Text("OK  .animate(run_time=1.4, rate_func=linear)",
                      font=MONO, font_size=15, color=MINT)
        tag_ok.move_to([-1.60, 2.10, 0])
        tag_ng = Text("NG  .animate.shift(UP)(run_time=1.4)",
                      font=MONO, font_size=15, color=RED)
        tag_ng.move_to([-1.60, -0.70, 0])
        err = Text("ValueError: 参数只能在方法之前传一次",
                   font=CN, font_size=18, color=RED)
        err.move_to([0.30, -1.35, 0])
        self.add(tag_ok, tag_ng, good, bad)

        self.play(good.animate(run_time=1.4, rate_func=linear)
                  .shift(RIGHT * (x1 - x0)))
        self.play(FadeIn(err), run_time=0.4)
        self.wait(0.5)
        self.play(FadeIn(foot("点完 .animate 就锁定参数，再调方法会报错")),
                  run_time=0.4)
        self.wait(1.4)
