# -*- coding: utf-8 -*-
"""ChangeSpeed.add_updater：让 updater 拿到变速后的 dt。"""
from manim import *


class UpdaterDt(Scene):
    def construct(self):
        title = Text("更新器：跟着变速走 vs 自己匀速走", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        en = Text("ChangeSpeed.add_updater  vs  add_updater",
                  font="Consolas", font_size=19, color=GREY_B)
        en.next_to(title, DOWN, buff=0.12)

        def row(y, color, zh, en):
            label = VGroup(
                Text(zh, font="STLiti", font_size=18, color=color),
                Text(en, font="Consolas", font_size=17, color=color),
            ).arrange(RIGHT, buff=0.12).move_to([-5.4, y, 0])
            dot = Dot(radius=0.28, color=color).move_to([-4.2, y, 0])
            line = Line([-4.6, y, 0], [4.6, y, 0],
                        color=GREY_D, stroke_width=2)
            return label, dot, line

        lab1, c1, rail1 = row(1.5, BLUE, "变速", "dt")
        lab2, c2, rail2 = row(-1.5, RED, "普通", "dt")
        self.add(title, en, lab1, lab2, rail1, rail2, c1, c2)

        def grow(mob, dt):
            mob.scale(1 + 0.28 * dt)

        # 源码默认 affects_speed_updaters=True，这里显式写出便于对照
        ChangeSpeed.add_updater(c1, grow)
        c2.add_updater(grow)
        note = Text("蓝色随速度节点忽快忽慢，红色始终匀速",
                    font="STLiti", font_size=19, color=YELLOW)
        note.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.4)
        self.play(ChangeSpeed(Wait(3),
                              speedinfo={0.4: 1, 0.5: 0.2,
                                         0.8: 0.2, 1: 1},
                              affects_speed_updaters=True))
        c1.clear_updaters()
        c2.clear_updaters()
        self.wait(0.5)
