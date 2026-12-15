# -*- coding: utf-8 -*-
"""108-2 实证：updater 的逐帧调用、call_updater 默认值、wait 期间不更新。"""
import os

os.environ["PATH"] = ("D:/manim-tools/TinyTeX/TinyTeX/bin/windows"
                      + os.pathsep + os.environ.get("PATH", ""))

from manim import *  # noqa: E402


def mix(code, cn, size=20, c1=YELLOW, c2=GREY_B):
    a = Text(code, font="Consolas", font_size=size, color=c1)
    b = Text(cn, font="STLiti", font_size=size, color=c2)
    return VGroup(a, b).arrange(RIGHT, buff=0.16, aligned_edge=DOWN)


class UpdaterCallCount(Scene):
    def construct(self):
        title = Text("updater 到底什么时候跑？", font="STLiti",
                     font_size=32, color=WHITE).to_edge(UP, buff=0.42)

        tracker = ValueTracker(0)
        counter = [0]
        dot = Dot(LEFT * 4, color=YELLOW, radius=0.14)

        def update(m):
            counter[0] += 1
            m.set_x(-4 + tracker.get_value())

        dot.add_updater(update)
        num = Integer(0, font_size=30, color=YELLOW)
        num.add_updater(lambda m: m.set_value(counter[0]))

        cap1 = mix("add_updater(f)", "默认不立刻执行，计数仍是 0",
                   19, GREEN_B).move_to([0, 1.9, 0])
        cap2 = mix("play(x.animate...)", "每一帧调一次，数字猛涨",
                   19, TEAL).move_to([0, -2.1, 0])
        cap3 = Text("非时间型 updater：wait() 期间不更新",
                    font="STLiti", font_size=19, color=RED_B
                    ).move_to([0, -2.75, 0])

        self.play(FadeIn(title), run_time=0.5)
        self.add(dot, num)
        self.play(FadeIn(cap1), run_time=0.5)
        self.wait(0.8)
        self.play(tracker.animate.set_value(7), run_time=2.4)
        final = counter[0]
        self.play(FadeIn(cap2, cap3), run_time=0.6)
        # wait 期间数字要定住，与说明一致
        num.clear_updaters()
        num.set_value(final)
        self.wait(1.4)
