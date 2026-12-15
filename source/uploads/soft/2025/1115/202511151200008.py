from manim import *

class ProgressArcDemo(Scene):
    def construct(self):
        t = ValueTracker(0.05)
        arc = always_redraw(lambda: AnnularSector(
            inner_radius=1.2, outer_radius=1.5, angle=t.get_value()*TAU,
            color=GREEN, fill_opacity=0.7))
        self.add(arc)
        self.play(t.animate.set_value(0.85), run_time=3)
        self.wait(1.5)
