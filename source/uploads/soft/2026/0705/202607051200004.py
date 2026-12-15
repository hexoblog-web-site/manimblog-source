from manim import *

CN = "STLiti"
MONO = "Consolas"


class GroupPackIntro(Scene):
    """VGroup 打包：把三个独立图形装进同一个组，一次 FadeIn 整组登场。"""

    def construct(self):
        header = VGroup(
            Text("VGroup 打包：", font=CN, font_size=28, color=YELLOW),
            Text("VGroup(...)", font=MONO, font_size=24, color=YELLOW),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.4)
        sub = Text("把多个对象装进同一个组", font=CN, font_size=18, color=GREY_B)
        sub.next_to(header, DOWN, buff=0.25)
        self.play(FadeIn(header), FadeIn(sub), run_time=0.5)

        c = Circle(radius=0.55, color=BLUE, stroke_width=3).move_to(LEFT * 3.6 + UP * 0.6)
        s = Square(side_length=1.05, color=YELLOW, stroke_width=3).move_to(DOWN * 0.6)
        t = Triangle(color=RED, stroke_width=3).scale(0.6).move_to(RIGHT * 3.6 + UP * 0.5)
        self.play(FadeIn(c), FadeIn(s), FadeIn(t), run_time=0.6)

        group = VGroup(c, s, t)
        self.play(group.animate.arrange(RIGHT, buff=0.9).move_to(ORIGIN), run_time=1.2)

        cap = VGroup(
            Text("打包后 ", font=CN, font_size=17, color=GOLD),
            Text("len(group)=3", font=MONO, font_size=17, color=GOLD),
            Text("，一行动画管全体", font=CN, font_size=17, color=GOLD),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 3.0)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.0)
