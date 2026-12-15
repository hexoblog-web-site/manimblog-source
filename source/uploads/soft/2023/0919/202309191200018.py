from manim import *

CN = "STLiti"
MONO = "Consolas"


class LifecycleHooks(Scene):
    """真实渲染验证 setup -> construct -> tear_down 的固定顺序。"""

    def setup(self):
        super().setup()
        self._tag = VGroup(
            Text("setup 已执行", font=CN, font_size=19, color=TEAL),
            Text("  ->  先跑", font=CN, font_size=19, color=TEAL),
        ).arrange(RIGHT, buff=0.05)

    def construct(self):
        title = VGroup(
            Text("场景生命周期", font=CN, font_size=32, color=BLUE_B),
            Text("setup -> construct -> tear_down", font=MONO,
                 font_size=17, color=BLUE_B),
        ).arrange(RIGHT, buff=0.22).to_edge(UP, buff=0.5)
        self.play(FadeIn(title), run_time=0.5)

        steps = VGroup(
            VGroup(
                Text("(1) setup", font=MONO, font_size=22, color=TEAL),
                Text("  初始化，先跑", font=CN, font_size=20, color=GREY_B),
            ).arrange(RIGHT, buff=0.05),
            VGroup(
                Text("(2) construct", font=MONO, font_size=22, color=GOLD),
                Text("  写动画的主场", font=CN, font_size=20, color=GREY_B),
            ).arrange(RIGHT, buff=0.05),
            VGroup(
                Text("(3) tear_down", font=MONO, font_size=22, color=RED_B),
                Text("  收尾，后跑", font=CN, font_size=20, color=GREY_B),
            ).arrange(RIGHT, buff=0.05),
        ).arrange(DOWN, buff=0.7, aligned_edge=LEFT).move_to([-2.4, 0.0, 0])
        self.play(FadeIn(steps[0], shift=RIGHT * 0.25), run_time=0.5)
        tag = self._tag.next_to(steps[0], RIGHT, buff=0.35)
        self.play(FadeIn(tag), run_time=0.4)

        circle = Circle(radius=0.85, color=BLUE_B).set_fill(BLUE_B, 0.25)
        circle.move_to([4.2, 0.0, 0])
        self.play(FadeIn(steps[1], shift=RIGHT * 0.25), run_time=0.5)
        self.play(GrowFromCenter(circle), run_time=0.8)

        self.play(FadeIn(steps[2], shift=RIGHT * 0.25), run_time=0.5)
        note = VGroup(
            Text("实测调用链：", font=CN, font_size=16, color=GREY_B),
            Text("setup -> construct -> tear_down", font=MONO,
                 font_size=16, color=RED_B),
        ).arrange(RIGHT, buff=0.15).move_to([0, -3.3, 0])
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.2)

    def tear_down(self):
        print("PROBE>>> tear_down 已调用")
        super().tear_down()
