from manim import *

class LabeledDotDemo(Scene):
    def construct(self):
        d1 = LabeledDot("A", radius=0.4, color=BLUE)
        d2 = LabeledDot("B", radius=0.4, color=YELLOW).shift(RIGHT*3)
        d3 = LabeledDot("C", radius=0.4, color=RED).shift(UP*2 + RIGHT*1.5)
        self.play(FadeIn(d1), FadeIn(d2), FadeIn(d3), run_time=1.5)
        poly = Polygon(*[d.get_center() for d in [d1,d2,d3]], color=WHITE)
        self.play(Create(poly), run_time=1)
        self.wait(0.5)
