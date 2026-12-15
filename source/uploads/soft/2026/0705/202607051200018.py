from manim import *
import numpy as np

CN = "STLiti"
MONO = "Consolas"


class GroupFunctionFinale(Scene):
    """综合：apply_function 组级点变换 + 整组 shift/rotate + AnimationGroup。"""

    def construct(self):
        header = VGroup(
            Text("综合应用：", font=CN, font_size=28, color=PINK),
            Text("apply_function / AnimationGroup", font=MONO, font_size=19, color=PINK),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.4)
        self.play(FadeIn(header), run_time=0.5)

        group = VGroup(
            Circle(radius=0.6, color=BLUE, stroke_width=3),
            Square(side_length=1.1, color=YELLOW, stroke_width=3),
            Triangle(color=RED, stroke_width=3).scale(0.65),
        ).arrange(RIGHT, buff=0.9).shift(DOWN * 0.4)
        self.play(FadeIn(group), run_time=0.6)

        t1 = VGroup(
            Text("apply_function：", font=CN, font_size=16, color=GOLD),
            Text("p -> p + RIGHT*1.5", font=MONO, font_size=16, color=GOLD),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 2.4)
        self.play(group.animate.apply_function(lambda p: p + RIGHT * 1.5), run_time=1.0)
        self.play(FadeIn(t1), run_time=0.3)

        t2 = VGroup(
            Text("非线性映射：", font=CN, font_size=16, color=GOLD),
            Text("p + UP*0.3*sin(2x)", font=MONO, font_size=16, color=GOLD),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 3.0)
        self.play(group.animate.apply_function(
            lambda p: p + UP * 0.3 * np.sin(p[0] * 2)), run_time=1.2)
        self.play(FadeIn(t2), run_time=0.3)

        moves = [m.animate.shift(UP * 0.6) for m in group]
        self.play(AnimationGroup(*moves, lag_ratio=0.1), run_time=0.9)
        self.play(group.animate.shift(LEFT * 1.2).rotate(PI / 8), run_time=1.0)

        cap = Text("对组操作 = 对每个成员操作，相对位置保持不变", font=CN,
                   font_size=17, color=GREY_B).move_to(DOWN * 3.5)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.0)
