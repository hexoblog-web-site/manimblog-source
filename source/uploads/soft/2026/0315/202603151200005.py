from manim import *

class ElbowConnectorDemo(Scene):
    def construct(self):
        b1 = Rectangle(width=1.8, height=0.9, color=BLUE).shift(LEFT * 2.4)
        b2 = Rectangle(width=1.8, height=0.9, color=YELLOW).shift(RIGHT * 2.4 + DOWN * 1.2)
        elbow = Elbow(width=1.2, angle=-PI/4, color=WHITE, stroke_width=4)
        self.play(Create(b1), Create(b2), run_time=1)
        self.play(Create(elbow), run_time=1)
        self.wait(0.5)
