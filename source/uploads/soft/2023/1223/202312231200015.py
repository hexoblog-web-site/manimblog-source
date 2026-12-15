from manim import *

CN = "STLiti"
MONO = "Consolas"


class TransformFamily(Scene):
    """变形替换：Transform/ReplacementTransform/TransformFromCopy/FadeTransform 均继承 Transform。"""

    def construct(self):
        title = VGroup(
            Text("变形替换：", font=CN, font_size=28, color=BLUE_B),
            Text("Transform / ReplacementTransform", font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        items = [
            ("Transform", "mobject -> target", RED_B),
            ("ReplacementTransform", "替换进场景", TEAL),
            ("TransformFromCopy", "保留原图形", GOLD),
        ]
        cards = VGroup()
        for i, (name, note, col) in enumerate(items):
            x = -4.3 + i * 4.3
            bg = RoundedRectangle(
                width=3.95, height=3.5, corner_radius=0.12,
                stroke_color=col, stroke_width=1.5,
                fill_color=col, fill_opacity=0.07,
            ).move_to([x, 0.3, 0])
            nm = Text(name, font=MONO, font_size=17, color=col).move_to([x, 1.25, 0])
            nt = Text(note, font=CN, font_size=13, color=GREY_B).move_to([x, -0.5, 0])
            cards.add(VGroup(bg, nm, nt))
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cards],
                              lag_ratio=0.24), run_time=1.7)

        s1 = Square(side_length=1.1, color=RED_B, fill_opacity=0.4).move_to([-4.3, 0.3, 0])
        c1 = Circle(radius=0.7, color=RED_B, fill_opacity=0.4).move_to([-4.3, 0.3, 0])
        self.play(FadeIn(s1), run_time=0.4)
        self.play(Transform(s1, c1), run_time=1.1)

        s2 = Square(side_length=1.1, color=TEAL, fill_opacity=0.4).move_to([0, 0.3, 0])
        c2 = Circle(radius=0.7, color=TEAL, fill_opacity=0.4).move_to([0, 0.3, 0])
        self.play(FadeIn(s2), run_time=0.4)
        self.play(ReplacementTransform(s2, c2), run_time=1.1)

        s3 = Square(side_length=1.1, color=GOLD, fill_opacity=0.4).move_to([4.3, 0.3, 0])
        c3 = Circle(radius=0.7, color=GOLD, fill_opacity=0.4).move_to([4.3, 0.3, 0])
        self.play(FadeIn(s3), run_time=0.4)
        self.play(TransformFromCopy(s3, c3), run_time=1.1)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=YELLOW),
            Text("ReplacementTransform", font=MONO, font_size=14, color=YELLOW),
            Text(" 只是 ", font=CN, font_size=15, color=YELLOW),
            Text("Transform", font=MONO, font_size=14, color=YELLOW),
            Text(" 加了 ", font=CN, font_size=15, color=YELLOW),
            Text("replace_mobject_with_target_in_scene=True", font=MONO, font_size=12, color=YELLOW),
            Text("。", font=CN, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 2.85)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.0)
