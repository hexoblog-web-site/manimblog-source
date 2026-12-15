from manim import *

CN = "STLiti"
MONO = "Consolas"


class MinimalScene(Scene):
    """最小 Scene：继承 Scene + 实现 construct(self)，就能渲染。"""

    def construct(self):
        title = VGroup(
            Text("第一个场景：最小骨架", font=CN, font_size=32, color=BLUE_B),
            Text("class Xxx(Scene): def construct(self)", font=MONO,
                 font_size=17, color=BLUE_B),
        ).arrange(RIGHT, buff=0.22).to_edge(UP, buff=0.5)
        self.play(FadeIn(title), run_time=0.6)

        rule = VGroup(
            VGroup(
                Text("1  继承 ", font=CN, font_size=21, color=TEAL),
                Text("Scene", font=MONO, font_size=21, color=TEAL),
            ).arrange(RIGHT, buff=0.04),
            VGroup(
                Text("2  实现 ", font=CN, font_size=21, color=GOLD),
                Text("construct(self)", font=MONO, font_size=21, color=GOLD),
            ).arrange(RIGHT, buff=0.04),
            VGroup(
                Text("3  动画写在 ", font=CN, font_size=21, color=RED_B),
                Text("construct", font=MONO, font_size=21, color=RED_B),
                Text(" 里", font=CN, font_size=21, color=RED_B),
            ).arrange(RIGHT, buff=0.04),
        ).arrange(DOWN, buff=0.55, aligned_edge=LEFT).move_to([-3.0, 0.0, 0])
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in rule],
                              lag_ratio=0.25), run_time=1.4)

        square = Square(side_length=1.6, color=YELLOW).set_fill(YELLOW, 0.18)
        square.move_to([3.8, 0.1, 0])
        circle = Circle(radius=0.9, color=TEAL).set_fill(TEAL, 0.18)
        circle.move_to(square.get_center())
        self.play(Create(square), run_time=0.8)
        self.play(Transform(square, circle), run_time=1.0)

        note = VGroup(
            Text("实测：类名随意，", font=CN, font_size=16, color=GREY_B),
            Text("Scene", font=MONO, font_size=16, color=GREY_B),
            Text(" 与 ", font=CN, font_size=16, color=GREY_B),
            Text("construct", font=MONO, font_size=16, color=GREY_B),
            Text(" 是硬要求。", font=CN, font_size=16, color=GREY_B),
        ).arrange(RIGHT, buff=0.03).move_to([0, -3.05, 0])
        self.play(FadeIn(note), run_time=0.4)
        self.wait(1.2)
