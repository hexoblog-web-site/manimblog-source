from manim import *

CN = "STLiti"
MONO = "Consolas"


class AnnotationDotLayers(Scene):
    """AnnotationDot：边框与内部两层，stroke_width 只加边框。"""

    def construct(self):
        title = Text("注释点：边框 + 内部", font=CN, font_size=34, color=BLUE_B)
        title.to_edge(UP, buff=0.45)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.8)

        specs = [
            (2, WHITE, BLUE, "2"),
            (6, WHITE, BLUE, "6"),
            (14, YELLOW, PINK, "14"),
            (26, GREEN, PURPLE, "26"),
        ]
        dots = VGroup(*[
            AnnotationDot(radius=0.44, stroke_width=w, stroke_color=sc, fill_color=fc)
            for w, sc, fc, _ in specs
        ]).arrange(RIGHT, buff=1.05).shift(UP * 0.35)

        for d in dots:
            self.play(GrowFromCenter(d), run_time=0.45)
        self.wait(0.4)

        caps = VGroup()
        for (_, _, _, txt), d in zip(specs, dots):
            k = Text("sw=" + txt, font=MONO, font_size=19, color=WHITE)
            caps.add(k.next_to(d, DOWN, buff=0.5))
        self.play(FadeIn(caps), run_time=0.6)
        self.wait(0.5)

        same = Text("宽高都是 0.88，肉眼却越来越胖", font=CN, font_size=21, color=YELLOW)
        same.next_to(caps, DOWN, buff=0.62)
        self.play(FadeIn(same, shift=UP * 0.12), run_time=0.8)
        self.wait(0.5)

        fact = VGroup(
            Text("width = height = 2 * radius = 0.88", font=MONO, font_size=20, color=TEAL),
            Text("描边以路径为中心，内外各占一半，不进包围盒", font=CN, font_size=20, color=GREY_B),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.9)
        self.play(Write(fact[0]), FadeIn(fact[1]), run_time=1.1)
        self.wait(2.4)
