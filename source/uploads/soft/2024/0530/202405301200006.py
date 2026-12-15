from manim import *

CN = "STLiti"
MONO = "Consolas"


class DotThreeKinds(Scene):
    """三个点类并列：Dot / LabeledDot / AnnotationDot。"""

    def construct(self):
        title = Text("三个点类", font=CN, font_size=36, color=BLUE_B)
        title.to_edge(UP, buff=0.5)
        sub = Text("它们都继承自 Dot，Dot 又继承自 Circle", font=CN, font_size=21, color=GREY_B)
        sub.next_to(title, DOWN, buff=0.16)
        self.play(FadeIn(title, shift=DOWN * 0.2), FadeIn(sub), run_time=0.9)

        d1 = Dot(radius=0.34, color=YELLOW)
        d2 = LabeledDot("a", radius=0.34, fill_color=GREEN)
        d3 = AnnotationDot(radius=0.34, stroke_width=8, stroke_color=WHITE, fill_color=BLUE)
        group = VGroup(d1, d2, d3).arrange(RIGHT, buff=2.4).shift(UP * 0.55)

        names = VGroup(
            Text("Dot", font=MONO, font_size=22, color=YELLOW),
            Text("LabeledDot", font=MONO, font_size=22, color=GREEN),
            Text("AnnotationDot", font=MONO, font_size=22, color=BLUE),
        )
        for n, d in zip(names, [d1, d2, d3]):
            n.next_to(d, DOWN, buff=0.55)
        descs = VGroup(
            Text("一个实心圆点", font=CN, font_size=19, color=GREY_B),
            Text("点里有标签", font=CN, font_size=19, color=GREY_B),
            Text("边框与内部两层", font=CN, font_size=19, color=GREY_B),
        )
        for t, n in zip(descs, names):
            t.next_to(n, DOWN, buff=0.2)

        self.play(LaggedStart(*[GrowFromCenter(g) for g in [d1, d2, d3]], lag_ratio=0.35), run_time=1.8)
        self.play(FadeIn(names), FadeIn(descs), run_time=0.7)
        self.wait(0.6)

        chain = Text("Dot(Circle)  <-  LabeledDot   |   AnnotationDot", font=MONO, font_size=21, color=TEAL)
        chain.to_edge(DOWN, buff=0.75)
        self.play(Write(chain), run_time=1.2)
        self.wait(2.2)
