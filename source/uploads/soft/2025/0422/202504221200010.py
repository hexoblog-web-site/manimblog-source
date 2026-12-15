# -*- coding: utf-8 -*-
"""ValueTracker 驱动点：tracker 存值、updater 每帧读值、animate.set_value 插值。"""
from manim import *


class TrackerMechanism(Scene):
    def construct(self):
        title = Text("一个数值，牵着点走", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        sub = Text("ValueTracker → updater → dot", font="Consolas",
                   font_size=17, color=GREY_B).next_to(title, DOWN, buff=0.12)
        self.add(title, sub)

        track = ValueTracker(0)
        line = NumberLine(x_range=[0, 10, 1], length=10).shift(DOWN * 0.4)
        dot = Dot(color=YELLOW, radius=0.14)
        dot.add_updater(lambda d: d.move_to(line.n2p(track.get_value())))
        def readout_text(v):
            return Text("%.2f" % v, font="Consolas", font_size=26, color=TEAL)

        readout = readout_text(0).next_to(dot, UP, buff=0.35)

        def upd_readout(m):
            pos = m.get_center()
            m.become(readout_text(track.get_value()))
            m.move_to(pos)

        readout.add_updater(upd_readout)
        self.add(line, dot, readout)

        note = Text("黄色点跟随 tracker 的当前值", font="STLiti",
                    font_size=18, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.3)
        self.play(track.animate.set_value(5), run_time=2.8)
        self.wait(0.3)
        note2 = Text("tracker 停在 5，点也停在 5", font="STLiti",
                     font_size=18, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeOut(note), run_time=0.2)
        self.play(FadeIn(note2), run_time=0.25)
        self.wait(0.4)
