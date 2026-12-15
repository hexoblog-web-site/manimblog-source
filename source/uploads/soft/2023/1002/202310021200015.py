from manim import *

CN = "STLiti"
MONO = "Consolas"


class TrackerDrive(Scene):
    """ValueTracker 驱动：set_value 不触发回调，场景帧 update(m, dt) 才调用 updater。0.22.1 实测。"""

    def construct(self):
        header = VGroup(
            Text("驱动更新：", font=CN, font_size=28, color=BLUE_B),
            Text("ValueTracker", font=MONO, font_size=22, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.35)
        self.play(FadeIn(header), run_time=0.5)

        tr = ValueTracker(1.0)
        circle = Circle(radius=1.0, color=BLUE_B, stroke_width=4)
        circle.add_updater(lambda m: m.set_width(tr.get_value() * 2))
        circle.shift(LEFT * 3.6 + DOWN * 0.3)
        self.play(FadeIn(circle), run_time=0.6)

        num = DecimalNumber(1.0, num_decimal_places=2, font_size=40, color=YELLOW)
        num.add_updater(lambda m: m.set_value(tr.get_value()))
        num.next_to(circle, RIGHT, buff=0.9)
        rad = Text("半径", font=CN, font_size=19, color=TEAL).next_to(num, LEFT, buff=0.25)
        self.play(FadeIn(num), FadeIn(rad), run_time=0.6)

        self.play(tr.animate.set_value(2.4), run_time=2.0)
        self.play(tr.animate.set_value(0.8), run_time=1.5)

        # 自定义 updater：实测回调签名是 (mobject, dt)
        dtbox = VGroup(
            Text("回调签名", font=CN, font_size=17, color=BLUE_B),
            Text("(mobject, dt)", font=MONO, font_size=17, color=TEAL),
        ).arrange(RIGHT, buff=0.12).move_to(UP * 2.2)
        self.play(FadeIn(dtbox), run_time=0.6)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=YELLOW),
            Text("set_value", font=MONO, font_size=15, color=YELLOW),
            Text(" 本身不触发回调，", font=CN, font_size=15, color=YELLOW),
            Text("update(dt)", font=MONO, font_size=15, color=YELLOW),
            Text(" 每帧才执行一次", font=CN, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 3.2)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.0)
