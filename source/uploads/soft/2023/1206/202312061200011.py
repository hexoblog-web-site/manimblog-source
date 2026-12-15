from manim import *

CN = "STLiti"
MONO = "Consolas"


class ReplacementIdentity(Scene):
    """ReplacementTransform 身份替换：唯一差别是把 replace_mobject_with_target_in_scene 打开。"""

    def construct(self):
        title = VGroup(
            Text("身份替换", font=CN, font_size=30, color=BLUE_B),
            Text("  ReplacementTransform", font=MONO, font_size=21, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.6)

        lbox = Rectangle(width=5.6, height=4.0, color=BLUE, stroke_width=2).shift(LEFT * 3.3 + DOWN * 0.15)
        rbox = Rectangle(width=5.6, height=4.0, color=MAROON, stroke_width=2).shift(RIGHT * 3.3 + DOWN * 0.15)
        self.play(Create(lbox), Create(rbox), run_time=0.6)

        ltag = Text("Transform", font=MONO, font_size=20, color=BLUE).move_to(lbox.get_top() + DOWN * 0.4)
        rtag = Text("ReplacementTransform", font=MONO, font_size=17, color=MAROON).move_to(rbox.get_top() + DOWN * 0.4)
        self.play(FadeIn(ltag, rtag), run_time=0.4)

        lsq = Square(side_length=1.1, color=GREEN, fill_opacity=0.4).move_to(lbox.get_center() + LEFT * 1.2 + DOWN * 0.2)
        lci = Circle(radius=0.58, color=BLUE, fill_opacity=0.55).move_to(lbox.get_center() + RIGHT * 1.2 + DOWN * 0.2)
        rsq = Square(side_length=1.1, color=GREEN, fill_opacity=0.4).move_to(rbox.get_center() + LEFT * 1.2 + DOWN * 0.2)
        rci = Circle(radius=0.58, color=BLUE, fill_opacity=0.55).move_to(rbox.get_center() + RIGHT * 1.2 + DOWN * 0.2)
        self.play(FadeIn(lsq, lci, rsq, rci), run_time=0.6)
        self.wait(0.3)

        self.play(Transform(lsq, lci), ReplacementTransform(rsq, rci), run_time=2.0)

        lnote = VGroup(
            Text("2 个对象：源 ", font=CN, font_size=15, color=BLUE),
            Text("square", font=MONO, font_size=15, color=BLUE),
            Text(" 仍在", font=CN, font_size=15, color=BLUE),
        ).arrange(RIGHT, buff=0.05).move_to(lbox.get_bottom() + UP * 0.45)
        rnote = VGroup(
            Text("1 个对象：只剩 ", font=CN, font_size=15, color=MAROON),
            Text("circle", font=MONO, font_size=15, color=MAROON),
        ).arrange(RIGHT, buff=0.05).move_to(rbox.get_bottom() + UP * 0.45)
        self.play(FadeIn(lnote, rnote), run_time=0.5)

        tip = VGroup(
            Text("唯一差别：", font=CN, font_size=15, color=YELLOW),
            Text("replace_mobject_with_target_in_scene=True", font=MONO, font_size=14, color=YELLOW),
        ).arrange(RIGHT, buff=0.06).to_edge(DOWN, buff=0.22)
        self.play(FadeIn(tip), run_time=0.5)
        self.wait(1.5)
