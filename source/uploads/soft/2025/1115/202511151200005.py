from manim import *

class AnnularSectorDemo(Scene):
    def construct(self):
        s = AnnularSector(inner_radius=1, outer_radius=2, angle=PI/2, color=BLUE, fill_opacity=0.5)
        self.play(DrawBorderThenFill(s), run_time=1.5)
        self.play(s.animate.set_fill(YELLOW, 0.6), run_time=2)
        self.wait(1.5)
