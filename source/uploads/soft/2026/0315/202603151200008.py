from manim import *

class FlowchartElbowDemo(Scene):
    def construct(self):
        boxes = VGroup(*[
            Rectangle(width=1.5, height=0.8, color=c).shift(x * RIGHT + y * UP)
            for c, x, y in [(BLUE, -2.5, 1), (YELLOW, 0, 0), (GREEN, 2.5, -1)]
        ])
        e1 = Elbow(width=0.9, angle=PI/4, color=WHITE, stroke_width=3).shift(LEFT * 1.25 + UP * 0.5)
        e2 = Elbow(width=0.9, angle=-PI/4, color=WHITE, stroke_width=3).shift(RIGHT * 1.25 + DOWN * 0.5)
        self.play(Create(boxes), run_time=1.2)
        self.play(Create(e1), Create(e2), run_time=1.5)
        self.wait(0.5)
