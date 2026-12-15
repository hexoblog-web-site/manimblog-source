# -*- coding: utf-8 -*-
import math
"""102-2 实证：non-time 型 updater 在 play 里跑、wait 里停；带 dt 才在 wait 里跑。"""
import os
os.environ["PATH"] = r"D:\manim-tools\TinyTeX\TinyTeX\bin\windows" + os.pathsep + os.environ.get("PATH", "")
from manim import *


class UpdaterFrames(Scene):
    def construct(self):
        title = Text("add_updater：play 每帧调用，wait 看 dt",
                     font="STLiti", font_size=30, color=WHITE)
        title.to_edge(UP, buff=0.38)

        track = Line([-3.5, 0.45, 0], [3.5, 0.45, 0], color=GREY_D, stroke_width=2)
        runner = Dot(RIGHT * 3.5 + UP * 0.45, color=BLUE, radius=0.13)
        counter = [0]

        def tick(m):
            counter[0] += 1
            m.set_text(str(counter[0]))
            m.move_to([0, -0.80, 0])

        num = Text("0", font="Consolas", font_size=42, color=GREEN_B)
        num.move_to([0, -0.80, 0])
        num.add_updater(tick)

        cap1 = Text("无 dt 的 updater：play 时涨，wait 时停",
                    font="STLiti", font_size=20, color=BLUE)
        cap1.move_to([0, -1.60, 0])

        self.play(FadeIn(title), FadeIn(track), FadeIn(runner),
                  FadeIn(cap1), run_time=0.7)
        self.add(num)
        self.play(runner.animate.move_to(LEFT * 3.5 + UP * 0.45), run_time=1.5)
        self.wait(1.2)
        frozen = counter[0]

        cap2 = Text("加入带 dt 的 updater 后，wait 也继续涨",
                    font="STLiti", font_size=19, color=ORANGE)
        cap2.move_to([0, -2.30, 0])
        spinner = Square(side_length=0.45, color=ORANGE, stroke_width=4).move_to([0, -2.95, 0])
        spinner.add_updater(lambda m, dt: m.rotate(dt * 90 * DEGREES))
        self.add(spinner)
        self.play(FadeIn(cap2), run_time=0.5)
        self.play(runner.animate.move_to(RIGHT * 3.5 + UP * 0.45), run_time=1.5)
        self.wait(1.0)
        grew = counter[0]
        num.clear_updaters()

        note = Text("停住 %d → 涨到 %d：分水岭是 updater 有没有 dt" % (frozen, grew),
                    font="STLiti", font_size=18, color=GREEN_B)
        note.move_to([0, -3.55, 0])
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.0)
