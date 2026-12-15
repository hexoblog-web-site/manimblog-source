from manim import *


class SquareToCircle(Scene):
    def construct(self):
        title = Text("第一个 Manim 动画", font="STLiti", font_size=36).to_edge(UP)
        self.add(title)

        circle = Circle()
        circle.set_fill(PINK, opacity=0.5)
        square = Square()
        square.rotate(PI / 4)

        self.play(Create(square))
        self.play(Transform(square, circle))
        self.play(FadeOut(square))
