from manim import *

class TangentLineDemo(Scene):
    def construct(self):
        axes = Axes(x_range=[-3, 3, 1], y_range=[-3, 3, 1])
        graph = axes.plot(lambda x: 0.3 * x * x - 1, color=BLUE)
        t = ValueTracker(0.45)

        dot = always_redraw(
            lambda: Dot(graph.point_from_proportion(t.get_value()), color=YELLOW)
        )
        tangent = always_redraw(
            lambda: TangentLine(graph, t.get_value(), length=3, color=RED)
        )

        self.play(Create(axes), Create(graph), run_time=1.5)
        self.add(dot, tangent)
        self.play(t.animate.set_value(0.85), run_time=3)
        self.play(t.animate.set_value(0.15), run_time=3)
        self.wait(1.5)
