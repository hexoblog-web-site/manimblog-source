# -*- coding: utf-8 -*-
"""152-3 实证：只有场景里存在带 dt 的 updater，wait() 才更新 updater。"""
from manim import *


class WaitTrap(Scene):
    def construct(self):
        title = Text("wait() 期间，updater 还在跑吗？",
                     font_size=31, color=WHITE)
        title.to_edge(UP, buff=0.38)

        counter = [0]

        def tick(m):
            counter[0] += 1
            m.set_value(counter[0])

        num = DecimalNumber(0, num_decimal_places=0,
                            font_size=34, color=GREEN_B)
        num.move_to([0, 0.85, 0])
        num.add_updater(tick)

        cap0 = Text("这是 updater 的调用次数（无 dt 形参）",
                    font_size=19, color=GREY_A)
        cap0.move_to([0, 1.65, 0])
        cap1 = Text("第一幕：play 之后 wait 1 秒 → 数字停住",
                    font_size=20, color=BLUE)
        cap1.move_to([0, -0.25, 0])

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(cap0), FadeIn(cap1), run_time=0.7)
        self.add(num)
        probe = Dot(radius=0.06, color=GREY_D).move_to([-4.6, 0.85, 0])
        self.play(FadeIn(probe), run_time=0.4)

        # 一段普通 play，让 updater 每帧被调用
        self.play(probe.animate.move_to([4.6, 0.85, 0]), run_time=1.4)
        self.wait(1.2)
        frozen = counter[0]

        cap2 = Text("第二幕：加入一个带 dt 的 updater → wait 时数字继续涨",
                    font_size=18, color=ORANGE)
        cap2.move_to([0, -1.15, 0])
        spinner = Square(side_length=0.5, color=ORANGE, stroke_width=4)
        spinner.move_to([0, -2.0, 0])
        spinner.add_updater(lambda m, dt: m.rotate(dt * 90 * DEGREES))
        self.add(spinner)

        self.play(FadeIn(cap2), run_time=0.5)
        self.wait(1.4)
        grew = counter[0]
        # 定住数字，避免后面 wait 时继续增长、和说明文字对不上
        num.clear_updaters()

        note = Text("停住 %d → 继续涨到 %d：判定看 updater 有没有 dt" %
                    (frozen, grew), font_size=19, color=GREEN_B)
        note.move_to([0, -2.85, 0])
        self.play(FadeIn(note), run_time=0.6)
        self.wait(0.8)
