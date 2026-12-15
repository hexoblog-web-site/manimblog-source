# -*- coding: utf-8 -*-
"""108-3 set_x / set_y 只改一个分量，分量独立运动。"""
import os

os.environ["PATH"] = ("D:/manim-tools/TinyTeX/TinyTeX/bin/windows"
                      + os.pathsep + os.environ.get("PATH", ""))

from manim import *  # noqa: E402


def mix(code, cn, size=20, c1=YELLOW, c2=GREY_B):
    a = Text(code, font="Consolas", font_size=size, color=c1)
    b = Text(cn, font="STLiti", font_size=size, color=c2)
    return VGroup(a, b).arrange(RIGHT, buff=0.16, aligned_edge=DOWN)


class SetXY(Scene):
    def construct(self):
        title = Text("set_x / set_y：只动一个分量", font="STLiti",
                     font_size=32, color=WHITE).to_edge(UP, buff=0.42)

        x, y = ValueTracker(0), ValueTracker(0)
        dot = Dot(color=YELLOW, radius=0.14)
        cross = VGroup(
            DashedLine(UP * 3, DOWN * 3, color=GREY_D),
            DashedLine(LEFT * 6, RIGHT * 6, color=GREY_D),
        )
        readout = DecimalNumber(0, num_decimal_places=2,
                                font_size=26, color=TEAL)
        readout.move_to([3.6, 2.4, 0])

        def update(m):
            m.move_to([x.get_value() - 3, y.get_value() - 1.2, 0])
            readout.set_value(x.get_value())

        dot.add_updater(update)

        cap1 = mix("set_x(x)", "只改 x，y 保持不动", 19, BLUE_B
                   ).move_to([-2.8, 2.45, 0])
        cap2 = mix("set_y(y)", "只改 y，x 保持不动", 19, GREEN_B
                   ).move_to([-2.8, -2.85, 0])
        note = Text("set_coord：先读当前分量，再 shift 差值",
                    font="STLiti", font_size=19, color=GREY_A
                    ).to_edge(DOWN, buff=0.42)

        self.play(FadeIn(title), run_time=0.5)
        self.play(Create(cross), run_time=0.6)
        self.add(dot, readout)
        self.play(FadeIn(cap1, cap2, note), run_time=0.6)
        self.play(x.animate.set_value(6), run_time=2.2)
        self.play(y.animate.set_value(3.4), run_time=2.0)
        self.wait(1.0)
