from manim import *

CN = "STLiti"
MONO = "Consolas"


class TransformVsReplacement(Scene):
    """同一对方形/圆：Transform 保留源对象，ReplacementTransform 换成目标对象。"""

    def construct(self):
        title = VGroup(
            Text("两种形变动画", font=CN, font_size=32, color=BLUE_B),
            Text("  Transform / ReplacementTransform", font=MONO, font_size=22, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.35)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        lbox = Rectangle(width=5.5, height=3.9, color=BLUE, stroke_width=2).shift(LEFT * 3.2 + DOWN * 0.25)
        rbox = Rectangle(width=5.5, height=3.9, color=MAROON, stroke_width=2).shift(RIGHT * 3.2 + DOWN * 0.25)
        self.play(Create(lbox), Create(rbox), run_time=0.6)

        ltag = Text("Transform", font=MONO, font_size=22, color=BLUE).move_to(lbox.get_top() + DOWN * 0.4)
        rtag = Text("ReplacementTransform", font=MONO, font_size=18, color=MAROON).move_to(rbox.get_top() + DOWN * 0.4)
        self.play(FadeIn(ltag), FadeIn(rtag), run_time=0.4)

        lsq = Square(color=GREEN, side_length=1.0).move_to(lbox.get_center() + LEFT * 1.3 + DOWN * 0.15)
        lci = Circle(color=BLUE, radius=0.5).move_to(lbox.get_center() + RIGHT * 1.3 + DOWN * 0.15)
        rsq = Square(color=GREEN, side_length=1.0).move_to(rbox.get_center() + LEFT * 1.3 + DOWN * 0.15)
        rci = Circle(color=BLUE, radius=0.5).move_to(rbox.get_center() + RIGHT * 1.3 + DOWN * 0.15)
        self.play(FadeIn(lsq), FadeIn(lci), FadeIn(rsq), FadeIn(rci), run_time=0.6)
        self.wait(0.4)

        self.play(Transform(lsq, lci), ReplacementTransform(rsq, rci), run_time=1.6)

        lnote = VGroup(
            Text("2 个对象：源 Square + 目标 Circle", font=CN, font_size=16, color=BLUE),
        ).move_to(lbox.get_bottom() + UP * 0.45)
        rnote = VGroup(
            Text("1 个对象：只有目标 Circle", font=CN, font_size=16, color=MAROON),
        ).move_to(rbox.get_bottom() + UP * 0.45)
        self.play(FadeIn(lnote), FadeIn(rnote), run_time=0.5)

        tip = VGroup(
            Text("唯一差别：", font=CN, font_size=16, color=YELLOW),
            Text("replace_mobject_with_target_in_scene", font=MONO, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 3.35)
        self.play(FadeIn(tip, shift=UP * 0.08), run_time=0.5)
        self.wait(2.2)
