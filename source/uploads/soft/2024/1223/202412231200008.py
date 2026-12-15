from manim import *

class LabelSizeDemo(Scene):
    def construct(self):
        d1 = LabeledDot(MathTex("x", font_size=24), radius=0.45)
        d2 = LabeledDot(MathTex("y", font_size=40), radius=0.6).shift(RIGHT*2)
        self.play(FadeIn(d1), FadeIn(d2))
        self.play(d1.animate.scale(1.3), run_time=2)
        self.wait(1.5)
