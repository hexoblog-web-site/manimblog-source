import numpy as np
from manim import *

CN = "STLiti"
MONO = "Consolas"


class RunTimeFrames(Scene):
    """0.22.1 实跑：run_time 决定帧数，15fps 下 0.4/1.0/2.0 秒 = 6/15/30 帧。"""

    def construct(self):
        title = VGroup(
            Text("run_time 决定帧数", font=CN, font_size=30, color=BLUE_B),
            Text("frames = run_time x fps", font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.22).to_edge(UP, buff=0.45)
        self.play(FadeIn(title), run_time=0.5)

        for i, (rt, n, col) in enumerate([
            (0.4, 6, TEAL), (1.0, 15, BLUE_B), (2.0, 30, GOLD)
        ]):
            y = 1.85 - i * 1.55
            track = Line([-6.0, y, 0], [1.0, y, 0],
                         stroke_color=GREY_B, stroke_width=2)
            ticks = VGroup(*[
                Line([x, y - 0.14, 0], [x, y + 0.14, 0],
                     stroke_color=col, stroke_width=1.6)
                for x in np.linspace(-6.0, 1.0, n)
            ])
            lab = VGroup(
                Text("run_time=", font=CN, font_size=14, color=col),
                Text("%.1f" % rt, font=MONO, font_size=14, color=col),
                Text("  ->  %d 帧" % n, font=CN, font_size=14, color=col),
            ).arrange(RIGHT, buff=0.06).move_to([4.0, y, 0])
            marker = Dot(color=col, radius=0.16).move_to([-6.0, y, 0])
            self.play(FadeIn(VGroup(track, ticks, lab, marker)), run_time=0.3)
            self.play(marker.animate.shift(RIGHT * 7.0),
                      run_time=rt, rate_func=linear)

        note = VGroup(
            Text("实测：", font=CN, font_size=14, color=YELLOW),
            Text("interpolate", font=MONO, font_size=14, color=YELLOW),
            Text(" 调用数 = 帧数 + 2，", font=CN, font_size=14, color=YELLOW),
            Text("begin", font=MONO, font_size=14, color=YELLOW),
            Text(" 与 ", font=CN, font_size=14, color=YELLOW),
            Text("finish", font=MONO, font_size=14, color=YELLOW),
            Text(" 各补一次。", font=CN, font_size=14, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to([0, -3.2, 0])
        self.play(FadeIn(note), run_time=0.4)
        self.wait(0.7)
