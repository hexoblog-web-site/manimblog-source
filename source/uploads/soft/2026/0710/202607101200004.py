from manim import *

CN = "STLiti"
MONO = "Consolas"


class UsingFlashBasic(Scene):
    """Flash 基础：0.22.1 实测 Flash 是 AnimationGroup，传 Mobject 时取 get_center()。"""

    def construct(self):
        header = VGroup(
            Text("闪光基础：", font=CN, font_size=28, color=YELLOW),
            Text("Flash", font=MONO, font_size=25, color=YELLOW),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.4)
        sub = Text("从中心向四周发射放射线条", font=CN, font_size=19, color=GREY_B)
        sub.next_to(header, DOWN, buff=0.25)
        self.play(FadeIn(header), FadeIn(sub), run_time=0.5)

        dot = Dot(color=PURE_YELLOW, radius=0.16).move_to(DOWN * 1.2)
        label = Text("目标点", font=CN, font_size=18, color=YELLOW)
        label.next_to(dot, DOWN, buff=0.3)
        self.play(FadeIn(dot), FadeIn(label), run_time=0.5)

        for _ in range(3):
            self.play(Flash(dot, run_time=0.5))
            self.wait(0.1)

        cap = VGroup(
            Text("每次 ", font=CN, font_size=17, color=GOLD),
            Text("run_time=0.5", font=MONO, font_size=17, color=GOLD),
            Text("，循环 3 次", font=CN, font_size=17, color=GOLD),
        ).arrange(RIGHT, buff=0.08).move_to(DOWN * 3.2)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.0)
