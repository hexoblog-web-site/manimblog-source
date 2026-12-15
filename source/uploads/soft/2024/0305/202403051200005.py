from manim import *

CN = "STLiti"
MONO = "Consolas"


class LifecycleHooks(Scene):
    """0.22.1 实测：setup -> construct -> tear_down 的固定调用顺序。"""

    def setup(self):
        super().setup()
        # setup 在 construct 之前被 renderer 调用，这里只挂一个标签
        self._tag = Text("setup 已执行", font=CN, font_size=22, color=TEAL)

    def construct(self):
        title = VGroup(
            Text("Scene 生命周期", font=CN, font_size=34, color=BLUE_B),
            Text("  setup  ->  construct  ->  tear_down", font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.2).to_edge(UP, buff=0.45)
        self.play(FadeIn(title), run_time=0.6)

        steps = VGroup(
            VGroup(Text("(1) setup", font=MONO, font_size=24, color=TEAL),
                   Text(" 初始化，先跑", font=CN, font_size=22, color=GREY_B)).arrange(RIGHT, buff=0.1),
            VGroup(Text("(2) construct", font=MONO, font_size=24, color=BLUE),
                   Text(" 写动画的主场", font=CN, font_size=22, color=GREY_B)).arrange(RIGHT, buff=0.1),
            VGroup(Text("(3) tear_down", font=MONO, font_size=24, color=MAROON),
                   Text(" 收尾，后跑", font=CN, font_size=22, color=GREY_B)).arrange(RIGHT, buff=0.1),
        ).arrange(DOWN, buff=0.6, aligned_edge=LEFT).move_to(LEFT * 2.7 + DOWN * 0.1)

        self.play(FadeIn(steps[0], shift=RIGHT * 0.2), run_time=0.5)
        tag = self._tag.next_to(steps[0], RIGHT, buff=0.3)
        self.play(FadeIn(tag), run_time=0.4)

        circle = Circle(radius=0.85, color=BLUE_B).set_fill(BLUE_B, opacity=0.25)
        circle.move_to(RIGHT * 3.6)
        self.play(FadeIn(steps[1], shift=RIGHT * 0.2), run_time=0.5)
        self.play(GrowFromCenter(circle), run_time=0.8)
        self.play(Circumscribe(circle, color=BLUE_B), run_time=0.6)

        self.play(FadeIn(steps[2], shift=RIGHT * 0.2), run_time=0.5)
        note = VGroup(
            Text("实测调用链：", font=CN, font_size=18, color=GREY_B),
            Text("setup -> construct -> tear_down", font=MONO, font_size=18, color=MAROON),
        ).arrange(RIGHT, buff=0.15).move_to(DOWN * 3.2)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(2.0)

    def tear_down(self):
        print("PROBE>>> tear_down 已调用")
        super().tear_down()
