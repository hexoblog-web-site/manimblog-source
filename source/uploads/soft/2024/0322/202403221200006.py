from manim import *

CN = "STLiti"
MONO = "Consolas"


class InheritanceChain(Scene):
    """ReplacementTransform 只做一件事：给 Transform 传 replace_mobject_with_target_in_scene=True。"""

    def construct(self):
        title = VGroup(
            Text("继承关系", font=CN, font_size=32, color=BLUE_B),
            Text("  ReplacementTransform -> Transform -> Animation", font=MONO, font_size=21, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.35)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        b1 = Rectangle(width=10.8, height=0.9, color=BLUE, stroke_width=2).shift(UP * 2.1)
        b2 = Rectangle(width=10.8, height=0.9, color=MAROON, stroke_width=2).shift(UP * 0.7)
        self.play(Create(b1), Create(b2), run_time=0.6)

        t1 = VGroup(
            Text("Transform", font=MONO, font_size=22, color=BLUE),
            Text("  (mobject, target_mobject, path_arc=0, ...)", font=MONO, font_size=16, color=BLUE),
            Text("   replace_mobject_with_target_in_scene = False", font=MONO, font_size=15, color=GREY_A),
        ).arrange(DOWN, buff=0.06).move_to(b1.get_center())
        self.play(FadeIn(t1), run_time=0.5)

        arr = VGroup(Text("继承并只改一个开关", font=CN, font_size=15, color=YELLOW)).move_to(UP * 1.4)
        self.play(FadeIn(arr), run_time=0.4)

        t2 = VGroup(
            Text("ReplacementTransform", font=MONO, font_size=20, color=MAROON),
            Text("  (mobject, target_mobject, **kwargs)", font=MONO, font_size=16, color=MAROON),
            Text("   replace_mobject_with_target_in_scene = True", font=MONO, font_size=15, color=GREY_A),
        ).arrange(DOWN, buff=0.06).move_to(b2.get_center())
        self.play(FadeIn(t2), run_time=0.5)

        code = Text("源码只有一行：", font=CN, font_size=16, color=GOLD).move_to(DOWN * 0.6 + LEFT * 3.4)
        self.play(FadeIn(code), run_time=0.4)

        lines = VGroup(
            Text("super().__init__(mobject, target_mobject,", font=MONO, font_size=16, color=TEAL),
            Text("    replace_mobject_with_target_in_scene=True, **kwargs)", font=MONO, font_size=16, color=TEAL),
        ).arrange(DOWN, buff=0.08, aligned_edge=LEFT).move_to(DOWN * 1.35 + RIGHT * 0.8)
        self.play(FadeIn(lines, shift=UP * 0.1), run_time=0.6)

        tip = VGroup(
            Text("另有 ", font=CN, font_size=15, color=YELLOW),
            Text("ApplyMethod", font=MONO, font_size=15, color=YELLOW),
            Text(" 也继承 Transform；Transform 本身不继承 ApplyMethod", font=CN, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 2.5)
        self.play(FadeIn(tip, shift=UP * 0.08), run_time=0.5)
        self.wait(2.4)
