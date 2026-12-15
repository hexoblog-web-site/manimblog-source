from manim import *

CN = "STLiti"
MONO = "Consolas"


class AddRemovePlayWait(Scene):
    """add / remove / play / wait 的签名与行为实测。"""

    def construct(self):
        title = VGroup(
            Text("四个核心动作", font=CN, font_size=32, color=BLUE_B),
            Text("  add / remove / play / wait", font=MONO, font_size=20, color=BLUE_B),
        ).arrange(RIGHT, buff=0.2).to_edge(UP, buff=0.45)
        self.play(FadeIn(title), run_time=0.6)

        lab_add = Text("add(*mobjects) -> Self", font=MONO, font_size=22, color=TEAL)
        lab_play = Text("play(*anim) -> None", font=MONO, font_size=22, color=BLUE)
        lab_rm = Text("remove(*mobjects) -> Self", font=MONO, font_size=22, color=MAROON)
        for lab, y in ((lab_add, UP * 1.5), (lab_play, UP * 0.2), (lab_rm, DOWN * 1.1)):
            lab.to_edge(LEFT, buff=0.6).shift(y)

        circle = Circle(color=TEAL).set_fill(TEAL, opacity=0.3)
        square = Square(color=BLUE).set_fill(BLUE, opacity=0.3)
        VGroup(circle, square).arrange(RIGHT, buff=1.4).shift(RIGHT * 1.6 + UP * 0.2)

        self.play(FadeIn(lab_add), run_time=0.4)
        self.play(FadeIn(circle, shift=UP * 0.2), run_time=0.5)
        self.play(FadeIn(square, shift=UP * 0.2), run_time=0.5)

        self.play(FadeIn(lab_play), run_time=0.4)
        self.play(Create(circle), Create(square), run_time=1.0)
        self.wait(0.8)

        self.play(FadeIn(lab_rm), run_time=0.4)
        self.play(FadeOut(square), run_time=0.6)
        self.wait(0.6)

        tip2 = VGroup(
            Text("add/remove ", font=MONO, font_size=17, color=GREY_B),
            Text("返回", font=CN, font_size=17, color=GREY_B),
            Text(" Self, play ", font=MONO, font_size=17, color=GREY_B),
            Text("返回", font=CN, font_size=17, color=GREY_B),
            Text(" None", font=MONO, font_size=17, color=GREY_B),
        ).arrange(RIGHT, buff=0.05)
        tip = VGroup(
            Text("实测：wait 的参数叫 duration，不是 run_time；", font=CN, font_size=17, color=GREY_B),
            tip2,
        ).arrange(DOWN, buff=0.15).move_to(DOWN * 3.1)
        self.play(FadeIn(tip), run_time=0.5)
        self.wait(1.8)
