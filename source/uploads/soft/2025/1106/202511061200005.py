from manim import *

class CrossDemo(Scene):
    def construct(self):
        t1 = Text("错误项", font="STLiti", font_size=36)
        t2 = Text("正确项", font="STLiti", font_size=36).shift(DOWN)
        self.play(FadeIn(t1), FadeIn(t2))
        cross = Cross(t1, stroke_color=RED)
        self.play(Create(cross), run_time=0.8)
        self.play(Indicate(t2, color=GREEN), run_time=0.8)
        self.wait(0.5)
