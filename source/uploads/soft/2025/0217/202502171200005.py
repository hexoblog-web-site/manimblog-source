from manim import *

class TangentDemo(Scene):
    def construct(self):
        c = Circle(radius=1.5, color=BLUE).shift(LEFT*2)
        t = TangentLine(c, alpha=0.25, length=3, color=YELLOW)
        self.play(Create(c), run_time=1)
        self.play(Create(t), run_time=1)
        self.wait(0.5)
