from manim import *

CN = "STLiti"
MONO = "Consolas"


class WaitParams(Scene):
    """wait(duration, stop_condition, frozen_frame) 实测。"""

    def construct(self):
        title = VGroup(
            Text("wait 的两个开关", font=CN, font_size=32, color=BLUE_B),
            Text("  stop_condition / frozen_frame", font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.2).to_edge(UP, buff=0.45)
        self.play(FadeIn(title), run_time=0.6)

        sig = Text("wait(duration=1.0, stop_condition=None, frozen_frame=None)",
                   font=MONO, font_size=18, color=TEAL).move_to(UP * 2.6)
        self.play(FadeIn(sig), run_time=0.5)

        counter = ValueTracker(0)
        num = DecimalNumber(0, num_decimal_places=0, font_size=34, color=BLUE)
        num.add_updater(lambda m: m.set_value(counter.get_value()))
        readout = VGroup(
            Text("stop_condition 调用帧数：", font=CN, font_size=24, color=GREY_B),
            num,
        ).arrange(RIGHT, buff=0.2).move_to(UP * 1.5)
        self.add(readout)

        def stop():
            counter.increment_value(1)
            return counter.get_value() >= 6

        self.wait(duration=2.0, stop_condition=stop, frozen_frame=False)
        result = Text("提前停：只等了 %d 帧，不到 2 秒" % int(counter.get_value()),
                      font=CN, font_size=24, color=MAROON).move_to(DOWN * 0.15)
        self.play(FadeIn(result), run_time=0.5)

        rules = VGroup(
            VGroup(Text("stop_condition", font=MONO, font_size=19, color=TEAL),
                   Text(" 每帧调用一次，返回 True 就停", font=CN, font_size=18, color=GREY_B)).arrange(RIGHT, buff=0.15),
            VGroup(Text("frozen_frame", font=MONO, font_size=19, color=BLUE),
                   Text(" True 静帧渲染更快，False 逐帧", font=CN, font_size=18, color=GREY_B)).arrange(RIGHT, buff=0.15),
            VGroup(Text("注意", font=CN, font_size=19, color=MAROON),
                   Text(" 静态 Wait 不能配 stop_condition", font=CN, font_size=18, color=GREY_B)).arrange(RIGHT, buff=0.15),
        ).arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to(DOWN * 2.1)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rules], lag_ratio=0.25), run_time=1.2)
        self.wait(2.0)
