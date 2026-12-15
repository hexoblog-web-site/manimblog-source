from manim import *
import numpy as np

def field(p):
    x, y, _ = p
    return np.array([-y, x, 0])

class VectorFieldDemo(Scene):
    def construct(self):
        axes = Axes(x_range=[-3,3], y_range=[-2,2])
        vf = VectorField(field, color=BLUE)
        self.add(axes)
        self.play(Create(vf), run_time=2)
        self.wait(0.5)
